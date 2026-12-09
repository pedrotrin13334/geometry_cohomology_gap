#include <stdio.h>
#include <stdlib.h>
static int P,T,NP;
static void mul_trunc(const int*A,const int*B,int*C){int i,j;for(i=0;i<=T;i++)C[i]=0;for(i=0;i<=T;i++){if(!A[i])continue;for(j=0;i+j<=T;j++){if(!B[j])continue;C[i+j]=(C[i+j]+A[i]*B[j])%P;}}}
static void compose(const int*A,const int*B,int*C){int Pw[128],tmp[128],i,k;for(k=0;k<=T;k++)C[k]=B[k];for(k=0;k<=T;k++)Pw[k]=B[k];for(i=2;i<=T;i++){mul_trunc(Pw,B,tmp);for(k=0;k<=T;k++)Pw[k]=tmp[k];if(A[i])for(k=0;k<=T;k++)C[k]=(C[k]+A[i]*Pw[k])%P;}}
static void inv_ei(int i,int*inv){int k,n,d,j;for(k=0;k<=T;k++)inv[k]=0;inv[1]=1;for(n=1;(d=1+n*(i-1))<=T;n++){long long b=1,coeff;for(j=1;j<=n;j++)b=b*(n*i-j+1)/j;coeff=b/d;if(n%2)coeff=-coeff;inv[d]=(int)(((coeff%P)+P)%P);}}
static void conjugate(const int*f,int i,int*h){int inv[128],y[128],pw[128],tmp[128],k,j;inv_ei(i,inv);compose(f,inv,y);for(k=0;k<=T;k++){h[k]=y[k];pw[k]=y[k];}for(j=2;j<=i;j++){mul_trunc(pw,y,tmp);for(k=0;k<=T;k++)pw[k]=tmp[k];}for(k=0;k<=T;k++)h[k]=(h[k]+pw[k])%P;}
static int is_id(const int*a){int k;for(k=0;k<=T;k++)if(k>1&&a[k])return 0;return 1;}
int main(){int a[128],b[128],c[128],d[128],e[128],i,k;P=3;T=13;NP=T+1;
 for(i=2;i<=T;i++){
   int ei[128]; for(k=0;k<=T;k++)ei[k]=0; ei[1]=1; ei[i]=1;
   int inv[128]; inv_ei(i,inv); compose(ei,inv,c);
   if(!is_id(c)){printf("INV FAIL i=%d\n",i);return 1;}
   conjugate(ei,i,d);
   for(k=0;k<=T;k++)if(d[k]!=ei[k]){printf("FIX FAIL i=%d\n",i);return 1;}
 }
 printf("inverse and fix checks passed\n");
 for(int trial=0;trial<1000;trial++){
   for(k=0;k<=T;k++){a[k]=rand()%3;b[k]=rand()%3;c[k]=rand()%3;}
   a[0]=b[0]=c[0]=0; a[1]=b[1]=c[1]=1;
   compose(a,b,e); compose(e,c,d);
   compose(b,c,e); compose(a,e,c);
   for(k=0;k<=T;k++)if(d[k]!=c[k]){printf("ASSOC FAIL trial=%d k=%d\n",trial,k);return 1;}
 }
 printf("associativity checks passed\n");
 return 0;}
