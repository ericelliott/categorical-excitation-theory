import numpy as np
# https://sites.google.com/a/umn.edu/mxp/student-projects/spring-2018/s18_youngs-double-slit-experiment-with-single-photons-and-quantum-eraser
observed=np.array([.160,.0406,.138])
# Unconstrained context-coordinate baseline, not a physical field model.
for n in (1,2):
    A=np.eye(3)[:n]
    rank=np.linalg.matrix_rank(A)
    print("training contexts",n,"rank",rank,"nullity",3-rank)
    # Every held-out coordinate is unconstrained by training.
    for j in range(n,3):
        assert np.all(A@np.eye(3)[j]==0)
print("held-out visibility admissible interval [0,1]")
print("constant baseline absolute errors",abs(observed[1:]-observed[0]))
# Executed: ranks 1,2; nullities 2,1; errors .1194,.022.
# Aggregate data alone do not identify a physical condition-to-lens mapping.
# No CET predictive score is claimed.
