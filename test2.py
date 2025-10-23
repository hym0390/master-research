from email.policy import default
from shutil import make_archive
from tabnanny import check
from tkinter import N
import numpy as np
import math
import random
from collections import defaultdict
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import decode
import initialization
import ga

P = [[[[10,15,6],[13,4,10],[30,13,15]],[[15,999,16],[999,5,12],[13,7,7]],[[6,13,6],[13,8,14],[12,7,999]],[[8,8,15],[13,999,16],[999,15,6]],[[999,999,12],[12,6,14],[8,13,15]],[[12,8,8],[12,6,999],[17,15,7]]],
     [[[6,8,16],[6,12,6],[999,12,13]],[[14,13,8],[13,7,8],[7,5,12]],[[8,999,12],[7,999,8],[17,6,8]],[[14,999,16],[8,8,16],[999,999,12]],[[999,7,13],[14,14,6],[13,8,14]]],
     [[[13,6,6],[6,12,5],[13,4,7]],[[8,5,12],[15,7,999],[4,8,12]],[[3,7,12],[12,4,7],[4,14,999]],[[999,999,999],[6,12,7],[7,999,12]],[[12,3,5],[5,12,5],[6,5,5]],[[7,999,16],[7,13,5],[7,7,12]],[[7,7,13],[14,999,999],[6,16,7]]],
     [[[5,999,13],[8,13,13],[8,7,7]],[[999,13,6],[7,12,12],[999,15,999]],[[7,12,12],[21,12,4],[6,15,8]],[[999,7,18],[7,15,13],[12,6,5]],[[15,7,8],[7,7,7],[5,14,8]]],
     [[[15,8,6],[5,12,12],[6,6,14]],[[12,6,999],[14,999,6],[14,999,6]],[[15,999,8],[6,12,999],[6,12,3]],[[7,12,3],[6,8,8],[5,8,7]],[[12,3,12],[999,12,8],[12,8,999]],[[12,8,999],[8,5,5],[13,999,999]]],
     [[[6,6,7],[13,13,8],[4,12,6]],[[999,9,8],[10,999,12],[6,6,6]],[[5,12,3],[5,14,999],[5,6,12]],[[14,999,13],[8,12,8],[7,15,6]],[[999,13,13],[999,7,8],[9,13,999]],[[12,5,999],[13,14,6],[13,12,12]],[[4,5,12],[6,6,6],[13,7,6]]]]
D = [[[999,3,1,2],[3,999,2,1],[1,2,999,1],[2,1,1,999]],
     [[999,2,1,1],[2,999,2,2],[1,2,999,1.5],[1,2,1.5,999]],
     [[999,1,2,1],[1,999,1,3],[2,1,999,1.5],[1,3,1.5,999]]]
F = [[[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3]],
     [[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3]],
     [[1,2,3],[1,2,3],[1,2,3],[2,3],[1,2,3],[1,2,3],[1,2,3]],
     [[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3]],
     [[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3]],
     [[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3]]]
M = [[[[1,2,3],[1,2,3],[1,2,3]],[[1,3],[2,3],[1,2,3]],[[1,2,3],[1,2,3],[1,2]],[[1,2,3],[1,3],[2,3]],[[3],[1,2,3],[1,2,3]],[[1,2,3],[1,2],[1,2,3]]],
     [[[1,2,3],[1,2,3],[2,3]],[[1,2,3],[1,2,3],[1,2,3]],[[1,3],[1,3],[1,2,3]],[[1,3],[1,2,3],[3]],[[2,3],[1,2,3],[1,2,3]]],
     [[[1,2,3],[1,2,3],[1,2,3]],[[1,2,3],[1,2],[1,2,3]],[[1,2,3],[1,2,3],[1,2]],[[],[1,2,3],[1,3]],[[1,2,3],[1,2,3],[1,2,3]],[[1,3],[1,2,3],[1,2,3]],[[1,2,3],[1],[1,2,3]]],
     [[[1,3],[1,2,3],[1,2,3]],[[2,3],[1,2,3],[2]],[[1,2,3],[1,2,3],[1,2,3]],[[2,3],[1,2,3],[1,2,3]],[[1,2,3],[1,2,3],[1,2,3]]],
     [[[1,2,3],[1,2,3],[1,2,3]],[[1,2],[1,3],[1,3]],[[1,3],[1,2],[1,2,3]],[[1,2,3],[1,2,3],[1,2,3]],[[1,2,3],[2,3],[1,2]],[[1,2],[1,2,3],[1]]],
     [[[1,2,3],[1,2,3],[1,2,3]],[[2,3],[1,3],[1,2,3]],[[1,2,3],[1,2],[1,2,3]],[[1,3],[1,2,3],[1,2,3]],[[2,3],[2,3],[1,2]],[[1,2],[1,2,3],[1,2,3]],[[1,2,3],[1,2,3],[1,2,3]]]]
M1 = [[[[1,2,3],[1,2,3],[1,2,3]],[[1,3],[2,3],[1,2,3]],[[1,2,3],[1,2,3],[1,2]],[[1,2,3],[1,3],[2,3]],[[3],[1,2,3],[1,2,3]],[[1,2,3],[1,2],[1,2,3]]],
     [[[1,2,3],[1,2,3],[2,3]],[[1,2,3],[1,2,3],[1,2,3]],[[1,3],[1,3],[1,2,3]],[[1,3],[1,2,3],[3]],[[2,3],[1,2,3],[1,2,3]]],
     [[[1,2,3],[1,2,3],[1,2,3]],[[1,2,3],[1,2],[1,2,3]],[[1,2,3],[1,2,3],[1,2]],[[],[1,2,3],[1,3]],[[1,2,3],[1,2,3],[1,2,3]],[[1,3],[1,2,3],[1,2,3]],[[1,2,3],[1],[1,2,3]]],
     [[[1,3],[1,2,3],[1,2,3]],[[2,3],[1,2,3],[2]],[[1,2,3],[1,2,3],[1,2,3]],[[2,3],[1,2,3],[1,2,3]],[[1,2,3],[1,2,3],[1,2,3]]],
     [[[1,2,3],[1,2,3],[1,2,3]],[[1,2],[1,3],[1,3]],[[1,3],[1,2],[1,2,3]],[[1,2,3],[1,2,3],[1,2,3]],[[1,2,3],[2,3],[1,2]],[[1,2],[1,2,3],[1]]],
     [[[1,2,3],[1,2,3],[1,2,3]],[[2,3],[1,3],[1,2,3]],[[1,2,3],[1,2],[1,2,3]],[[1,3],[1,2,3],[1,2,3]],[[2,3],[2,3],[1,2]],[[1,2],[1,2,3],[1,2,3]],[[1,2,3],[1,2,3],[1,2,3]]]]

#OS = [1,3,6,2,4,3,1,5,6,4,1,2,6,4,5,3,1,5,6,1,3,6,4,3,2,4,6,5,1,2,5,2,3,6,3,5]


#FS = [1,1,1,1,1,1,3,3,3,3,3,2,2,2,2,2,2,2,3,3,3,3,3,1,1,1,1,1,1,1,1,1,1,1,1,1]
#FS2 = [3,1,1,2,2,3,2]
#FS1 = [1,3,2,2,3,1,1]
#FS2 = [3,1,1,1,2,3,2]
'''
OS1 = [1,5,6,1,3,4,4,3,5,2,6,2,4,4,3,1,6,1,5,3,6,1,5,6,2,5,3,5,6,4,6,2,2,3,3,1]
FS1 = [1,1,1,1,1,1,3,3,3,3,3,2,2,2,2,2,2,2,1,1,1,1,1,2,2,2,2,2,2,3,3,3,3,3,3,3]
MS1 = [2,1,2,3,1,1,2,3,1,1,3,2,1,2,2,1,2,1,2,2,1,2,1,2,1,2,3,1,2,2,3,3,2,1,2,3]
LS1 = [5,5,2,3,3,3,4,4,4,4,4,3,3,3,3,3,1,3,3,3,3,2,3,4,4,4,4,4,2,4,4,4,2,2,2,4]
L1 = [[4, 4, 4, 4, 4], [4, 4, 4, 4, 4], [10, 10], [7, 7, 6], [7, 7, 6], [10, 4, 6], 
      [4, 4, 4, 3], [5, 3, 3, 4], [4, 4, 4, 3], [4, 4, 4, 3], [2, 4, 4, 5], [3, 2, 5], 
      [4, 4, 2], [3, 3, 4], [4, 4, 2], [4, 4, 2], [10], [4, 3, 3], [2, 4, 4], 
      [4, 4, 2], [4, 3, 3], [5, 5], [4, 4, 2], [4, 4, 4, 1],
      [4, 4, 4, 1], [4, 4, 4, 1], [2, 3, 1, 7], [4, 4, 4, 1], [4, 9], [4, 3, 3, 4],
      [4, 4, 4, 2], [3, 5, 3, 3], [9, 5], [7, 7], [7, 7], [4, 4, 4, 2]]

OS2 = [2,3,1,4,4,6,2,6,3,5,1,3,3,3,1,5,2,5,5,2,3,6,4,6,2,6,5,1,6,5,4,1,6,3,4,1]
FS2 = [1,1,1,1,1,1,2,2,2,2,2,3,3,3,3,3,3,3,2,2,2,2,2,1,1,1,1,1,1,3,3,3,3,3,3,3]
MS2 = [2,2,1,1,1,2,2,1,2,1,1,2,3,1,2,2,1,3,3,3,1,2,2,1,2,2,1,3,2,3,1,2,2,1,1,3]
LS2 = [7,8,5,5,5,5,4,3,3,2,4,3,3,3,3,3,2,3,1,3,3,3,2,4,3,3,4,4,3,4,4,4,2,2,1,2]
L2 = [[3, 2, 2, 4, 3, 2, 4], [3, 3, 2, 2, 1, 2, 2, 5], [4, 4, 4, 4, 4], [4, 4, 4, 4, 4], [4, 4, 4, 4, 4], [4, 4, 4, 4, 4],
      [4, 4, 4, 3], [5, 5, 5], [4, 6, 5], [8, 7], [4, 4, 4, 3], 
      [4, 4, 2], [4, 3, 3], [4, 4, 2], [4, 4, 2], [2, 3, 5], [4, 6], [4, 4, 2], 
      [10], [4, 3, 3], [4, 3, 3], [4, 4, 2], [5, 5], 
      [4, 3, 3, 3], [3, 4, 6], [3, 5, 5], [2, 2, 3, 6], [4, 4, 4, 1], [2, 4, 7], 
      [4, 4, 4, 2], [3, 5, 2, 4], [4, 4, 4, 2], [7, 7], [7, 7], [14], [5, 9]]
'''
N = [20, 15, 10, 10, 13, 14]


AGV_state = [[0,0,0],[0,0,0],[0,0,0]]
AGV_batter = [[50,50,50],[50,50,50],[50,50,50]]
AGV_station = [[0,0,0],[0,0,0],[0,0,0]]
AGV_capacity = 4
batter_unloaded = 1
batter_loaded = 2

pop_makespan = []  #当前种群中每一个个体的makespan
#best_schedule = []  #当前最优makespan调度方案
makespan = []  #每一代的最优makespan
best_makespan_record = []
best_makespan = 9999   #当前最优makespan
total_loop_times = 3000 #规定迭代次数
pop_size = 30
r_crossover = 0.8
r_mutation = 0.3
global_best = {
    'makespan': float('inf'),
    'schedule': None
}

def plot_convergence_curve(makespan):
    iterations = range(len(makespan))
    plt.figure(figsize=(10, 6))
    plt.plot(iterations, makespan, 'b-', linewidth=1.5)
    plt.xlabel('Iteration', fontsize=12)
    plt.ylabel('Makespan', fontsize=12)
    plt.title('Convergence Curve', fontsize=14)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.savefig('convergence_curve.png', dpi=300)
    plt.show()

pop = initialization.initialization(P, F, N, AGV_state, AGV_batter, AGV_station, AGV_capacity, D, M, pop_size)
for i in range(total_loop_times):
     print('第',i,'代')
     if i == 0:     #如果是第一次迭代，需要计算种群中所有个体的makespan
          for idx, individual in enumerate(pop):
               m_schedule = decode.decode(individual[0], individual[1], individual[2], individual[3], individual[4], P, AGV_batter, AGV_station, AGV_state, AGV_capacity, D, M)[1]
               individual_makespan = ga.calculate_makespan(m_schedule)
               pop_makespan.append(individual_makespan)
               #individual['makespan'] = individual_makespan  # 个体级存储
     r = random.uniform(0, 1)  # 生成一个0到1之间的随机数
     if r < r_crossover:  # 如果随机数小于交叉概率，则进行交叉
          crossover_idx1 = ga.binary_tournament_selection(pop)
          crossover_idx2 = ga.binary_tournament_selection(pop)
          if crossover_idx1 != crossover_idx2:  # 如果两个个体的索引不同，则进行交叉
               OS_P1 = pop[crossover_idx1][0]
               FS_P1 = pop[crossover_idx1][1]
               MS_P1 = pop[crossover_idx1][2]
               LS_P1 = pop[crossover_idx1][3]
               L_P1 = pop[crossover_idx1][4]
               OS_P2 = pop[crossover_idx2][0]
               FS_P2 = pop[crossover_idx2][1]
               MS_P2 = pop[crossover_idx2][2]
               LS_P2 = pop[crossover_idx2][3]
               L_P2 = pop[crossover_idx2][4]
               OS_C = ga.crossover_OS(OS_P1, OS_P2)  #  进行工序交叉
               OS_C1 = OS_C[0]
               OS_C2 = OS_C[1]
               FSMS_C = ga.crossover_FS(P, M, LS_P1, L_P1, FS_P1, MS_P1, LS_P2, L_P2, FS_P2, MS_P2)  #  进行机器交叉
               FS_C1 = FSMS_C[0]
               FS_C2 = FSMS_C[1]
               MS_C1 = FSMS_C[2]
               MS_C2 = FSMS_C[3]
               pop[crossover_idx1][0] = OS_C1  #  将交叉后的个体替换原个体
               pop[crossover_idx1][1] = FS_C1
               pop[crossover_idx1][2] = MS_C1
               pop[crossover_idx2][0] = OS_C2 #  将交叉后的个体替换原个体
               pop[crossover_idx2][1] = FS_C2
               pop[crossover_idx2][2] = MS_C2
               print('OS_C1:',OS_C1)
               print('FS_C1:',FS_C1)
               print('MS_C1:',MS_C1)
               print('LS_P1:',LS_P1)
               print('L_P1:',L_P1)        
               print('OS_C2:',OS_C2)
               print('FS_C2:',FS_C2)
               print('MS_C2:',MS_C2)
               print('LS_P2:',LS_P2)
               print('L_P2:',L_P2)
               #print('M:',M)
               m_schedule_1 = decode.decode(OS_C1, FS_C1, MS_C1, LS_P1, L_P1, P, AGV_batter, AGV_station, AGV_state, AGV_capacity, D, M)[1]
               makes_pan_1 = ga.calculate_makespan(m_schedule_1) #  计算交叉后的个体1的makespan
               pop_makespan[crossover_idx1] = makes_pan_1  #  更新种群中个体的makespan
               m_schedule_2 = decode.decode(OS_C2, FS_C2, MS_C2, LS_P2, L_P2, P, AGV_batter, AGV_station, AGV_state, AGV_capacity, D, M)[1]
               makes_pan_2 = ga.calculate_makespan(m_schedule_2) #  计算交叉后的个体1的makespan
               pop_makespan[crossover_idx2] = makes_pan_2  #  更新种群中个体的makespan
     r = random.uniform(0, 1)  # 生成一个0到1之间的随机数
     if r < r_mutation:  # 如果随机数小于变异概率，则进行变异
          mutation_idx = ga.binary_tournament_selection(pop)  # 选择一个个体进行变异
          OS_P = pop[mutation_idx][0]  # 取出变异个体的OS
          FS_P = pop[mutation_idx][1]  # 取出变异个体的FS
          MS_P = pop[mutation_idx][2]  # 取出变异个体的MS
          LS_P = pop[mutation_idx][3]  # 取出变异个体的LS
          L_P = pop[mutation_idx][4]  # 取出变异个体的L
          OS_C = ga.mutation_OS(OS_P)  #  进行工序变异
          FSMS_C = ga.mutation_FS(P, M, LS_P, L_P, FS_P, MS_P)  #  进行机器变异
          FS_C = FSMS_C[0]
          MS_C = FSMS_C[1]
          MS_C = ga.mutation_MS(MS_C, FS_C, P, M)
          pop[mutation_idx][0] = OS_C #  将交叉后的个体替换原个体
          pop[mutation_idx][1] = FS_C
          pop[mutation_idx][2] = MS_C
          print('OS_C:',OS_C)
          print('FS_C:',FS_C)
          print('MS_C:',MS_C)
          print('LS_P:',LS_P)
          print('L_P:',L_P)
          #print('M:',M)
          m_schedule = decode.decode(OS_C, FS_C, MS_C, LS_P, L_P, P, AGV_batter, AGV_station, AGV_state, AGV_capacity, D, M1)[1]
          makes_pan_mu = ga.calculate_makespan(m_schedule) #  计算交叉后的个体的makespan
          pop_makespan[mutation_idx] = makes_pan_mu  #  更新种群中个体的makespan
     min_makespan_now = min(pop_makespan)  #  找出种群中当前的最优makespan
     best_makespan_now_idx = pop_makespan.index(min_makespan_now)
     #min_makespan_now = min_entry[1]  #  找出种群中当前的最优makespan
     makespan.append(min_makespan_now)  #  将当前种群的最优makespan加入到makespan列表中
     #print('best_makespan:',best_makespan)
     #print('min_makespan_now:',min_makespan_now)
     
     if min_makespan_now < best_makespan:  # 如果当前种群的最优makespan小于之前的最优makespan，则更新最优makespan
          best_makespan = min_makespan_now  # 更新最优makespan
          #print('best_makespan:', best_makespan)
          best_schedule = pop[best_makespan_now_idx]  # 更新最优调度方案
     
     best_makespan_record.append(best_makespan)  #  将当前种群的最优makespan加入到best_makespan_record列表中

print('makes_pan:',makespan)
schedule = decode.decode(best_schedule[0], best_schedule[1], best_schedule[2], best_schedule[3], best_schedule[4], P, AGV_batter, AGV_station, AGV_state, AGV_capacity, D, M)
agv_schedule = schedule[0]  # 提取AGV调度记录
m_schedule = schedule[1]  # 提取机器调度记录
decode.plot_gantt(agv_schedule, m_schedule)
plot_convergence_curve(best_makespan_record)
