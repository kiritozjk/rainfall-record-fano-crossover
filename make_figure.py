import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
s=np.linspace(-3,3,301)
fig,ax=plt.subplots(figsize=(6.4,3.4))
for p in (.1,.3,.7):
    ax.plot(s,1+(1-p)*np.exp(-s),label=f'p = {p:g}')
ax.axhline(1,ls='--',lw=.9,color='gray')
ax.set(xlabel='Crossover offset s',ylabel='Limiting Fano factor',ylim=(0,20))
ax.legend(frameon=False)
ax.grid(alpha=.2)
fig.tight_layout()
fig.savefig(Path(__file__).parent/'crossover.pdf')
