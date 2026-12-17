#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

/* G1f split census: for each nonempty proper support mask of Z/m, compute
   the numbers of distinct canonical-word pairs contributed by
   root-id words, reflection words, and root-rotation words separately.
   Uses the exact evaluation for m>=17 (no wrap/valuation degeneracies):
     root id: signature determined by z = #{a : e_w(a)==0};
     reflection: signature determined by (F,Z) with F=[e_w(a*)=0],
       Z=#unoriented pairs {a,tau(a)} with e_w(a)+e_w(tau(a))==0;
     root rotation: cycle type determined by C_w*|T| mod m^2.
   Output: mask<TAB>idcnt<TAB>reflcnt<TAB>rotcnt
*/

#define MAXW 2000
#define MAXTERMS 64
#define MAXID 256
#define MAXRF 4096

typedef struct { int sl; int sh; int c; } Term;
typedef struct { int alpha, beta, nt; Term t[MAXTERMS]; } Sym;

static Sym syms[MAXW];
static int nw=0;

static void build_sym(int idx,int m,const char*w){
    int alpha=1,beta=0;
    Term terms[MAXTERMS]; int nt=0;
    for(const char*p=w;*p;++p){
        int ah,bh; Term eh[8]; int neh=0;
        if(*p=='R'){ah=1;bh=1;eh[0]=(Term){1,0,1};neh=1;}
        else if(*p=='r'){ah=1;bh=-1;eh[0]=(Term){1,-1,-1};neh=1;}
        else {ah=-1;bh=0;neh=0;}
        Term ntarr[MAXTERMS*2]; int nn=0;
        for(int i=0;i<nt;i++){
            int sl=terms[i].sl*ah;
            int sh=(terms[i].sl*bh+terms[i].sh)%m; if(sh<0)sh+=m;
            ntarr[nn++]=(Term){sl,sh,terms[i].c};
        }
        for(int i=0;i<neh;i++){
            int sh=eh[i].sh%m; if(sh<0)sh+=m;
            ntarr[nn++]=(Term){eh[i].sl,sh,eh[i].c};
        }
        Term comb[MAXTERMS]; int nc=0;
        for(int i=0;i<nn;i++){
            int found=-1;
            for(int j=0;j<nc;j++) if(comb[j].sl==ntarr[i].sl&&comb[j].sh==ntarr[i].sh){found=j;break;}
            if(found>=0) comb[found].c+=ntarr[i].c;
            else comb[nc++]=ntarr[i];
        }
        nt=0;
        for(int j=0;j<nc;j++) if(comb[j].c) terms[nt++]=comb[j];
        int oldalpha=alpha;
        alpha=oldalpha*ah;
        beta=(oldalpha*bh+beta)%m; if(beta<0)beta+=m;
    }
    syms[idx].alpha=alpha; syms[idx].beta=beta; syms[idx].nt=nt;
    for(int i=0;i<nt;i++) syms[idx].t[i]=terms[i];
}

int main(int argc,char**argv){
    if(argc<4){fprintf(stderr,"usage: %s m wordsfile outfile\n",argv[0]);return 1;}
    int m=atoi(argv[1]); const char*wordfile=argv[2]; const char*outfile=argv[3];
    FILE*f=fopen(wordfile,"r"); if(!f){perror("words");return 1;}
    char buf[64];
    while(fgets(buf,sizeof buf,f)&&nw<MAXW){
        buf[strcspn(buf,"\r\n")]=0; if(!buf[0])continue;
        build_sym(nw,m,buf); nw++;
    }
    fclose(f);
    fprintf(stderr,"split census: loaded %d words, m=%d\n",nw,m);
    FILE*out=fopen(outfile,"w");
    fprintf(out,"mask\tidcnt\treflcnt\trotcnt\n");
    uint32_t total=1u<<m;
    int *e=(int*)malloc(sizeof(int)*m);
    int hist_id[64]={0}, hist_rf[64]={0}, hist_rot[64]={0};
    int hist_joint[64][64]; memset(hist_joint,0,sizeof hist_joint);
    int minid=999,minrf=999,minrot=999,mintot=999;
    uint32_t minsample=0; int minsid=0,minsrf=0;
    for(uint32_t mask=1; mask<total-1; ++mask){
        int idseen[MAXID]; int nid=0;
        int rfF[MAXRF], rfZ[MAXRF]; int nrf=0;
        int rotseen[64]; int nrot=0;
        /* empty word root id z=m is implicit via z==m if needed */
        idseen[nid++]=m; /* identity word */
        for(int wi=0;wi<nw;wi++){
            Sym*S=&syms[wi];
            for(int a=0;a<m;a++){
                int val=0;
                for(int j=0;j<S->nt;j++){
                    int sl=S->t[j].sl,sh=S->t[j].sh;
                    int pos=(sl*a+sh)%m; if(pos<0)pos+=m;
                    if((mask>>pos)&1) val+=S->t[j].c;
                }
                e[a]=val;
            }
            int alpha=S->alpha,beta=S->beta;
            if(alpha==1){
                if(beta%m==0){
                    int z=0; for(int a=0;a<m;a++) if(e[a]==0)z++;
                    int dup=0; for(int k=0;k<nid;k++) if(idseen[k]==z){dup=1;break;}
                    if(!dup && nid<MAXID) idseen[nid++]=z;
                } else {
                    int j=beta%m; int jj=j<m-j?j:m-j;
                    int sum=0; for(int a=0;a<m;a++) sum+=e[a];
                    /* cycle type class only depends on E=sum mod m^2; encode 0, m-multiple or generic; for m prime and length<=8 E=0 iff C==0 else generic. */
                    int cat;
                    int E=sum%(m*m); if(E<0)E+=m*m;
                    if(E==0) cat=0; else if(E%m==0) cat=1; else cat=2;
                    int key=jj*4+cat;
                    int dup=0; for(int k=0;k<nrot;k++) if(rotseen[k]==key){dup=1;break;}
                    if(!dup && nrot<64) rotseen[nrot++]=key;
                }
            } else {
                int inv2=(m+1)/2;
                int astar=(int)(((long long)beta*inv2)%m);
                int F=(e[astar]==0);
                int Z=0; int seen[256]={0}; seen[astar]=1;
                for(int a=0;a<m;a++){
                    if(seen[a])continue;
                    int b=(alpha*a+beta)%m; if(b<0)b+=m;
                    seen[a]=1; seen[b]=1;
                    if(b==a)continue;
                    if(e[a]+e[b]==0)Z++;
                }
                int dup=0; for(int k=0;k<nrf;k++) if(rfF[k]==F&&rfZ[k]==Z){dup=1;break;}
                if(!dup && nrf<MAXRF){rfF[nrf]=F;rfZ[nrf]=Z;nrf++;}
            }
        }
        int tot=nid+nrf+nrot;
        fprintf(out,"%u\t%d\t%d\t%d\n",mask,nid,nrf,nrot);
        if(nid<64)hist_id[nid]++;
        if(nrf<64)hist_rf[nrf]++;
        if(nrot<64)hist_rot[nrot]++;
        if(nid<64&&nrf<64)hist_joint[nid][nrf]++;
        if(nid<minid)minid=nid;
        if(nrf<minrf)minrf=nrf;
        if(nrot<minrot)minrot=nrot;
        if(tot<mintot){mintot=tot;minsample=mask;minsid=nid;minsrf=nrf;}
    }
    fclose(out); free(e);
    printf("m=%d min_id=%d min_refl=%d min_rot=%d min_total=%d sample=%u (id=%d refl=%d)\n",
           m,minid,minrf,minrot,mintot,minsample,minsid,minsrf);
    printf(" hist_id:"); for(int i=0;i<64;i++) if(hist_id[i])printf(" %d:%d",i,hist_id[i]); printf("\n");
    printf(" hist_refl:"); for(int i=0;i<64;i++) if(hist_rf[i])printf(" %d:%d",i,hist_rf[i]); printf("\n");
    printf(" hist_rot:"); for(int i=0;i<64;i++) if(hist_rot[i])printf(" %d:%d",i,hist_rot[i]); printf("\n");
    printf(" joint min pairs:");
    for(int i=0;i<64;i++) for(int j=0;j<64;j++) if(hist_joint[i][j] && i+j<=mintot+0) printf(" (%d,%d):%d",i,j,hist_joint[i][j]);
    printf("\n");
    return 0;
}
