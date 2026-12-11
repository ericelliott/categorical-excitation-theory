import numpy as np
from dataclasses import dataclass, replace
from itertools import product
I=np.eye(2); X=np.array([[0,1],[1,0]]); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]); H=(X+Z)/np.sqrt(2)
k=np.kron
zero=np.array([1,0]); one=np.array([0,1]); plus=H@zero
bell=(k(zero,zero)+k(one,one))/np.sqrt(2)
singlet=(k(zero,one)-k(one,zero))/np.sqrt(2)
def rho(v): return np.outer(v,v.conj())
def effects(a): return ((np.eye(len(a))+a)/2,(np.eye(len(a))-a)/2)
@dataclass(frozen=True)
class Lens:
    field: np.ndarray
    context: tuple
    def get(self): return self.context
    def set(self,c): return replace(self,context=tuple(c))
    def read(self):
        es=self.context
        assert np.allclose(sum(es),np.eye(len(self.field)))
        assert all(np.allclose(e,e.conj().T) and np.min(np.linalg.eigvalsh(e))>=-1e-10 for e in es)
        return np.array([np.trace(self.field@e).real for e in es])
def view(v,*es): return Lens(rho(v),es).read()
def joint(v,a,b): return view(v,*(k(e,f) for e,f in product(effects(a),effects(b)))).reshape(2,2)
def exp(v,a): return view(v,*effects(a))@[1,-1]
def check(name,actual,expected):
    np.testing.assert_allclose(actual,expected,atol=1e-10,rtol=0); print(name+': PASS')
def main():
    l=Lens(rho(plus),effects(X)); m=l.set(effects(Z)); check('lens field invariance',m.field,l.field); check('lens GetPut',l.set(l.get()).read(),l.read()); check('lens PutPut',m.set(effects(Y)).read(),l.set(effects(Y)).read()); check('lens PutGet',m.get(),effects(Z))
    for phi in np.linspace(0,2*np.pi,33):
        a=np.array([1,np.exp(1j*phi)])/np.sqrt(2)
        check('interference',view(a,*effects(X)),[(1+np.cos(phi))/2,(1-np.cos(phi))/2])
        check('open interferometer',view(a,*effects(Z)),[.5,.5])
        for d in [0,.3,1]:
            v=(k(zero,zero)+np.exp(1j*phi)*k(one,np.array([d,np.sqrt(1-d*d)])))/np.sqrt(2)
            check('partial path marking',joint(v,X,Z).sum(1),[(1+d*np.cos(phi))/2,(1-d*np.cos(phi))/2])
        v=(k(zero,zero)+np.exp(1j*phi)*k(one,one))/np.sqrt(2)
        j=joint(v,X,X); check('eraser marginal',j.sum(1),[.5,.5]); check('eraser conditional',j[:,0]/j[:,0].sum(),[(1+np.cos(phi))/2,(1-np.cos(phi))/2]); check('eraser antifringe',j[:,1]/j[:,1].sum(),[(1-np.cos(phi))/2,(1+np.cos(phi))/2])
    a,ap=Z,X; b,bp=(Z+X)/np.sqrt(2),(Z-X)/np.sqrt(2)
    check('CHSH',abs(sum(s*exp(singlet,k(u,v)) for s,u,v in [(1,a,b),(1,a,bp),(1,ap,b),(-1,ap,bp)])),2*np.sqrt(2))
    for u,v in product([X,Y,Z,b,bp],repeat=2):
        j=joint(singlet,u,v); check('no signaling A',j.sum(1),[.5,.5]); check('no signaling B',j.sum(0),[.5,.5])
    square=[[k(X,I),k(I,X),k(X,X)],[k(I,Y),k(Y,I),k(Y,Y)],[k(X,Y),k(Y,X),k(Z,Z)]]
    for idx,ctx in enumerate(square+list(map(list,zip(*square)))):
        es=[np.linalg.multi_dot([effects(a)[s] for a,s in zip(ctx,bits)]) for bits in product(range(2),repeat=3)]
        probs=view(bell,*es); check('Peres-Mermin parity',probs@np.array([(-1)**sum(bits) for bits in product(range(2),repeat=3)]),-1 if idx==5 else 1)
    for phi in np.linspace(0,2*np.pi,17):
        u=np.cos(phi/2)*I-1j*np.sin(phi/2)*X
        check('Rabi oscillation',view(zero,*(u.conj().T@e@u for e in effects(Z))),[np.cos(phi/2)**2,np.sin(phi/2)**2])
    for n in [1,2,4,16,64]:
        u=np.cos(np.pi/(2*n))*I-1j*np.sin(np.pi/(2*n))*X
        p=view(zero,*(u.conj().T@e@u for e in effects(Z)))[0]
        check('Zeno conditional survival',p**n,np.cos(np.pi/(2*n))**(2*n))
    v=k(bell,bell); bells=[bell,(k(zero,zero)-k(one,one))/np.sqrt(2),(k(zero,one)+k(one,zero))/np.sqrt(2),singlet]
    # Reorder 0123 to 0312, so outer and inner pairs are adjacent.
    v=v.reshape(2,2,2,2).transpose(0,3,1,2).reshape(16)
    j=view(v,*(k(rho(a),rho(b)) for a,b in product(bells,repeat=2))).reshape(4,4)
    check('entanglement swapping',j,np.eye(4)/4)
if __name__=='__main__': main()
