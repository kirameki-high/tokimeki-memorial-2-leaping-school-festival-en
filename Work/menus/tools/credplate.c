// Rebuild the ten still pictures behind the scrolling credits.
// credplate STR MASK OFFSETS OUTPREFIX -> OUT.plates (float planes per shot), OUT.info (per frame: shot, picture gain, text gain)
#include "mdec.h"
#define O 200
enum{SH=5000,NS=10};
static const int B0[NS+1]={0,155,295,435,575,715,855,995,1135,1275,NF};
static float*V;static u8*S;static int o[NF],Q[NF];static float g[NF],tg[NF];
static u8 mk(int t,int x,int y){return S[(y+o[t]+O)*W+x];}
int main(int c,char**v){vinit();load(v[1]);V=malloc((long)PS*NF*4);static Fr f;static u8 b[20000];for(int t=0;t<NF;t++){gather(t,b);if(dec(b,FN[t]*CH,&f)<0)return 1;Q[t]=f.q;topix(&f,V+(long)t*PS);}
 FILE*p=fopen(v[2],"rb");S=calloc(W,SH+400);fread(S,W,SH,p);fclose(p);p=fopen(v[3],"r");for(int t=0;t<NF;t++)fscanf(p,"%d",o+t);fclose(p);
 float*P=calloc((long)PS*NS,4);static float sw[PS],ss[PS];
 for(int s=0;s<NS;s++){float*pl=P+(long)s*PS;int a=B0[s],e=B0[s+1],pa=a+(s==0||s==NS-1?47:33),pe=s==NS-1?1453:a+(s?107:123);if(s==0)pe=123;
  // start from the per-pixel median, so letters the mask missed cannot leave streaks
  for(int i=0;i<PS;i++){int h[256]={0},n=0;for(int t=pa;t<pe;t++){int x,y;if(i<W*H)x=i%W,y=i/W;else{int j=(i-W*H)%(W*H/4);x=j%(W/2)*2;y=j/(W/2)*2;}if(mk(t,x,y))continue;h[(int)V[(long)t*PS+i]]++;n++;}
   if(n<6){n=0;memset(h,0,sizeof h);for(int t=pa;t<pe;t++)h[(int)V[(long)t*PS+i]]++,n++;}int k=0,q=0;for(;q<255;q++){k+=h[q];if(2*k>=n)break;}pl[i]=q+.5f;}
  for(int it=1;it<4;it++){memset(sw,0,sizeof sw);memset(ss,0,sizeof ss);for(int t=pa;t<pe;t++){float w=1.f/(Q[t]*Q[t]);float*F=V+(long)t*PS;for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(!mk(t,x,y)){int i=y*W+x;if(it&&fabs(F[i]-pl[i])>40-8*it)continue;sw[i]+=w;ss[i]+=w*F[i];}
    for(int y=0;y<H/2;y++)for(int x=0;x<W/2;x++)if(!mk(t,2*x,2*y)&&!mk(t,2*x+1,2*y)&&!mk(t,2*x,2*y+1)&&!mk(t,2*x+1,2*y+1))for(int k=0;k<2;k++){int i=W*H+k*W*H/4+y*W/2+x;if(it&&fabs(F[i]-pl[i])>40-8*it)continue;sw[i]+=w;ss[i]+=w*F[i];}}
   int miss=0;for(int i=0;i<PS;i++)if(sw[i]>0)pl[i]=ss[i]/sw[i];else miss++;
   if(it==3)printf("shot %d kept median %d; ",s,miss);
   if(0)for(int k=0,ww=W,hh=H,of=0;k<3;k++){for(int r=0;r<300&&miss;r++){static float cp[PS];memcpy(cp+of,pl+of,ww*hh*4);for(int y=0;y<hh;y++)for(int x=0;x<ww;x++)if(cp[of+y*ww+x]<0){float q=0;int m=0;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++)if(y+j>=0&&y+j<hh&&x+i>=0&&x+i<ww&&cp[of+(y+j)*ww+x+i]>=0)q+=cp[of+(y+j)*ww+x+i],m++;if(m)pl[of+y*ww+x]=q/m;}}of+=ww*hh;ww=W/2;hh=H/2;}}
  double worst=0;int wt=0;for(int t=a;t<e;t++){float*F=V+(long)t*PS;double fp=0,pp=0;for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(!mk(t,x,y)){fp+=F[y*W+x]*pl[y*W+x];pp+=pl[y*W+x]*pl[y*W+x];}g[t]=t>=pa&&t<pe?1:fp/pp>1?1:fp/pp;
   double d=0;int k=0;for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(!mk(t,x,y))d+=fabs(F[y*W+x]-g[t]*pl[y*W+x]),k++;d/=k;if(d>worst)worst=d,wt=t;}
  printf("worst difference %.2f at %d\n",worst,wt);}
 // brightness of the letters themselves: 98th percentile of masked pixels
 for(int t=0;t<NF;t++){float*F=V+(long)t*PS;int h[256]={0},n=0;for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(S[(y+o[t]+O)*W+x]==255)h[(int)F[y*W+x]]++,n++;int k=0,q=255;for(;q>0;q--){k+=h[q];if(k>n*.05)break;}tg[t]=n>20?q:-1;}
 printf("letters:");for(int t=60;t<NF;t+=(t>1440?5:60))printf(" %d:%.0f",t,tg[t]);puts("");
 char q[300];sprintf(q,"%s.plates",v[4]);p=fopen(q,"wb");fwrite(P,4,(long)PS*NS,p);fclose(p);sprintf(q,"%s.info",v[4]);p=fopen(q,"w");for(int s=0;s<NS;s++)for(int t=B0[s];t<B0[s+1];t++)fprintf(p,"%d %.4f\n",s,g[t]);fclose(p);}
