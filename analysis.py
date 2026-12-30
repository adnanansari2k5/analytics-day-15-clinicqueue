"""One synthetic appointment book. Minutes from opening. Python 3.10+."""
import csv
from itertools import accumulate
from statistics import mean
DURATIONS=[18,14,8,6,4,18,14,8,6,4,10,10]

def run(durations,gap):
    assert len(durations)==12 and min(durations)>0 and 0<=gap<=10
    # Reserve gap extra minutes after each of the two longer first slots.
    # Reclaim them after the fourth slot in each block.
    spacing=[10+gap,10,10,10-gap,10]*2+[10,10]
    slots=list(accumulate(spacing,initial=0))[:-1]
    end=0
    rows=[]
    for i,(slot,duration) in enumerate(zip(slots,durations),1):
        start=max(slot,end)
        end=start+duration
        rows.append((i,slot,duration,start,start-slot,end))
    return rows

if __name__=='__main__':
    with open('results.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['extra_minutes','visit','slot','duration','start','wait','finish'])
        for gap in range(9):
            rows=run(DURATIONS,gap)
            assert rows[-1][-1]==120 and rows[-1][1]==110
            assert all(a[-1]<=b[3] for a,b in zip(rows,rows[1:]))
            waits=[x[4] for x in rows]
            print(gap,sum(waits),max(waits),round(mean(waits),2))
            for row in rows: out.writerow([gap,*row])
    assert run([10]*12,0)[-1][4]==0
    reverse=run(DURATIONS[::-1],8)
    print('Reversed order finish',reverse[-1][-1])
