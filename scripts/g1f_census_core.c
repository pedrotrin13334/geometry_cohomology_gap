#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXW 2000
#define MAXTERMS 64
#define MAXPAIRS 128

typedef struct { int sl; int sh; int c; } Term;
typedef struct { int alpha, beta, nt; Term t[MAXTERMS]; } Sym;
typedef struct { int cls; uint32_t c[7]; } Pair;

static Sym syms[MAXW];
static char words[MAXW][16];
static int nw=0;

static void build_sym(int idx, int m, const char *w){
    int alpha=1, beta=0;
    Term terms[MAXTERMS]; int nt=0;
    for(const char *p=w; *p; ++p){
        int ah,bh; Term eh[8]; int neh=0;
        if(*p=='R'){ ah=1; bh=1; eh[0]=(Term){1,0,1}; neh=1; }
        else if(*p=='r'){ ah=1; bh=-1; eh[0]=(Term){1,-1,-1}; neh=1; }
        else { ah=-1; bh=0; neh=0; }
        Term ntarr[MAXTERMS*2]; int nn=0;
        for(int i=0;i<nt;i++){
            int sl=terms[i].sl*ah;
            int sh=(terms[i].sl*bh + terms[i].sh);
            sh%=m; if(sh<0) sh+=m;
            ntarr[nn++]=(Term){sl,sh,terms[i].c};
        }
        for(int i=0;i<neh;i++){
            int sh=eh[i].sh%m; if(sh<0) sh+=m;
            ntarr[nn++]=(Term){eh[i].sl,sh,eh[i].c};
        }
        /* combine */
        Term comb[MAXTERMS]; int nc=0;
        for(int i=0;i<nn;i++){
            int found=-1;
            for(int j=0;j<nc;j++) if(comb[j].sl==ntarr[i].sl && comb[j].sh==ntarr[i].sh){found=j;break;}
            if(found>=0) comb[found].c += ntarr[i].c;
            else comb[nc++]=ntarr[i];
        }
        nt=0;
        for(int j=0;j<nc;j++) if(comb[j].c!=0) terms[nt++]=comb[j];
        int oldalpha=alpha;
        alpha = oldalpha*ah;
        beta = (oldalpha*bh + beta)%m; if(beta<0) beta+=m;
    }
    syms[idx].alpha=alpha; syms[idx].beta=beta; syms[idx].nt=nt;
    for(int i=0;i<nt;i++) syms[idx].t[i]=terms[i];
}

static inline void add_cycles(uint32_t *c, int m, int E, int L){
    int mm=m*m;
    E %= mm; if(E<0) E+=mm;
    if(L==1){
        if(E==0) c[0]+= (uint32_t)mm;
        else if(E%m==0) c[2]+= (uint32_t)m;
        else c[3]+= 1;
    } else if(L==2){
        if(E==0) c[1]+= (uint32_t)mm;
        else if(E%m==0) c[5]+= (uint32_t)m;
        else c[6]+= 1;
    } else { /* L==m */
        if(E==0) c[2]+= (uint32_t)mm;
        else if(E%m==0) c[3]+= (uint32_t)m;
        else c[4]+= 1;
    }
}

static int pair_cmp(const Pair *a,const Pair*b){
    if(a->cls!=b->cls) return a->cls-b->cls;
    for(int i=0;i<7;i++) if(a->c[i]!=b->c[i]) return (a->c[i]>b->c[i])?1:-1;
    return 0;
}

int main(int argc,char**argv){
    if(argc<4){ fprintf(stderr,"usage: %s m wordsfile outfile [thr]\n",argv[0]); return 1; }
    int m=atoi(argv[1]);
    const char *wordfile=argv[2];
    const char *outfile=argv[3];
    int thr = argc>4?atoi(argv[4]):17;
    FILE *f=fopen(wordfile,"r");
    if(!f){perror("words"); return 1;}
    char buf[64];
    while(fgets(buf,sizeof buf,f) && nw<MAXW){
        buf[strcspn(buf,"\r\n")]=0;
        if(!buf[0]) continue;
        strncpy(words[nw],buf,15); words[nw][15]=0;
        build_sym(nw,m,words[nw]);
        nw++;
    }
    fclose(f);
    fprintf(stderr,"loaded %d words, m=%d\n",nw,m);
    FILE *out=fopen(outfile,"w");
    fprintf(out,"mask\tlb\n");
    uint32_t total=1u<<m;
    int minlb=999; uint64_t hist[128]={0}; long long below=0;
    int *e = (int*)malloc(sizeof(int)*m);
    for(uint32_t mask=1; mask<total-1; ++mask){
        Pair pairs[MAXPAIRS]; int np=0;
        /* identity word pair: root id, all m^3 fixed points */
        memset(&pairs[0],0,sizeof(Pair));
        pairs[0].cls=0; pairs[0].c[0]=(uint32_t)(m*m*m); np=1;
        for(int wi=0; wi<nw; ++wi){
            Sym *S=&syms[wi];
            for(int a=0;a<m;a++){
                int val=0;
                for(int j=0;j<S->nt;j++){
                    int sl=S->t[j].sl, sh=S->t[j].sh;
                    int pos=(sl*a+sh)%m; if(pos<0) pos+=m;
                    if((mask>>pos)&1) val += S->t[j].c;
                }
                e[a]=val;
            }
            Pair pr; memset(&pr,0,sizeof pr);
            int alpha=S->alpha, beta=S->beta;
            if(alpha==1){
                if(beta%m==0){
                    pr.cls=0;
                    for(int a=0;a<m;a++) add_cycles(pr.c,m,e[a],1);
                } else {
                    int j=beta%m; int jj= j< m-j? j : m-j;
                    pr.cls=1+jj;
                    int sum=0; for(int a=0;a<m;a++) sum+=e[a];
                    add_cycles(pr.c,m,sum,m);
                }
            } else {
                pr.cls=1;
                int inv2=(m+1)/2;
                int astar=( (long long)beta*inv2)%m;
                add_cycles(pr.c,m,e[astar],1);
                int seen[200]={0}; seen[astar]=1;
                for(int a=0;a<m;a++){
                    if(seen[a]) continue;
                    int b=(alpha*a+beta)%m; if(b<0)b+=m;
                    seen[a]=1; seen[b]=1;
                    if(b==a) continue;
                    add_cycles(pr.c,m,e[a]+e[b],2);
                }
            }
            /* insert if new */
            int dup=0;
            for(int k=0;k<np;k++) if(pair_cmp(&pairs[k],&pr)==0){dup=1;break;}
            if(!dup && np<MAXPAIRS) pairs[np++]=pr;
        }
        int lb=np;
        if(lb<minlb) minlb=lb;
        if(lb<128) hist[lb]++;
        if(lb<thr){ below++; fprintf(out,"%u\t%d\n",mask,lb); }
        else fprintf(out,"%u\t%d\n",mask,lb);
    }
    fclose(out);
    free(e);
    printf("m=%d words=%d minlb=%d below_thr=%lld hist:",m,nw,minlb,below);
    for(int i=0;i<60;i++) if(hist[i]) printf(" %d:%llu",i,(unsigned long long)hist[i]);
    printf("\n");
    return 0;
}
