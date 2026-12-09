// Isolated synthetic exploration; Node.js, no dependencies, no R5 data.
function run(){
 const P={rho:4,delta:3,beta:.2,gamma:1,p0:.5};
 const pstar=(e,a,b)=> (P.gamma*P.p0+e*a)/(P.gamma+e*(a+b));
 const roots=(rho,a,b)=>{const S=a+b,A=-P.beta*S,B=rho*a-P.delta*S-P.beta*P.gamma,C=P.gamma*(rho*P.p0-P.delta),D=B*B-4*A*C;return D>=0? [(-B+Math.sqrt(D))/(2*A),(-B-Math.sqrt(D))/(2*A)].filter(x=>x>0).sort((x,y)=>x-y):[]};
 const rhs=(x,s,a,b,rho)=>{let [e,p]=x;return [s+e*(rho*p-P.delta)-P.beta*e*e,P.gamma*(P.p0-p)+e*(a*(1-p)-b*p)]};
 const sim=(x,T,dt,s,a,b,rho=P.rho)=>{const n=Math.ceil(T/dt),h=T/n;const add=(x,k,c)=>x.map((v,i)=>v+c*k[i]);for(let i=0;i<n;i++){let k1=rhs(x,s,a,b,rho),k2=rhs(add(x,k1,h/2),s,a,b,rho),k3=rhs(add(x,k2,h/2),s,a,b,rho),k4=rhs(add(x,k3,h),s,a,b,rho);x=x.map((v,j)=>v+h*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6);if(x[0]<-1e-12||x[1]<-1e-12||x[1]>1+1e-12)throw Error("state domain");}return x};
 const jac=(e,p,s,a,b,rho)=>{const fe=rho*p-P.delta-2*P.beta*e,fp=rho*e,ge=a-(a+b)*p,gp=-P.gamma-e*(a+b),trace=fe+gp,det=fe*gp-fp*ge;return {trace,det,eigenvalues:trace*trace>=4*det?[(trace+Math.sqrt(trace*trace-4*det))/2,(trace-Math.sqrt(trace*trace-4*det))/2]:null}};
 const pulse=(duration,dt,rho=4)=>{const seed=sim([0,.5],duration,dt,.5,9,1,rho);return {duration,seed,after:sim(seed,100,dt,0,9,1,rho)}};
 const rs=roots(4,9,1), eqs=[0,...rs].map(e=>({e,p:pstar(e,9,1),...jac(e,pstar(e,9,1),0,9,1,4)}));
 const steps=[.01,.005].map(dt=>({dt,pulses:[.1,1,5].map(t=>pulse(t,dt)),noFeedback:pulse(5,dt,0),balanced:sim([0,.5],60,dt,.2,1,1),reversal:sim([rs[1],pstar(rs[1],9,1)],100,dt,0,1,9),replacement:sim([rs[1],pstar(rs[1],9,1)],100,dt,0,18,2)}));
 const ranks=[0,.01,.2,1].map(e=>{const h=1e-5,a=1,b=1;const da=(pstar(e,a+h,b)-pstar(e,a-h,b))/(2*h),db=(pstar(e,a,b+h)-pstar(e,a,b-h))/(2*h);return {e,detNumeric:db-da,detExact:-e/(1+2*e)}});
 const scan=[3,3.4,3.6,3.8,4,4.2,5,6,6.2].map(rho=>({rho,roots:roots(rho,9,1)}));
 const composition=[0,.2,1].map(e1=>{const e2=1,p1=pstar(e1,1,1),p2=pstar(e2,1,1),e3=e1*p1*e2*p2;return {e1,e2,e3,p3:pstar(e3,9,1),det3:-e3/(1+10*e3),rank:2+(e1>0?1:0)+(e2>0?1:0)+(e3>0?1:0)+1}});
 const balance=steps[1].balanced[0],expected=(-1+Math.sqrt(1+4*.2*.2))/(2*.2);
 if(Math.abs(balance-expected)>1e-8||eqs[1].det>=0||eqs[2].det<=0||steps[1].pulses[0].after[0]>1e-6||Math.abs(steps[1].pulses[2].after[0]-rs[1])>1e-6||Math.abs(steps[1].pulses[2].after[0]-steps[0].pulses[2].after[0])>1e-6||ranks.some(x=>Math.abs(x.detNumeric-x.detExact)>1e-8))throw Error("checks failed");
 return {parameters:P,eqs,steps,ranks,scan,composition,checks:"PASS: balance, saddle and stable branch, seed dependence, step halving, determinant finite difference"};
}
console.log(JSON.stringify(run(), null, 2));
