from email.policy import default
from tabnanny import check
from tkinter import N
import numpy as np
import math
import random
from collections import defaultdict
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.colors import ListedColormap
from decode import *
from collections import defaultdict


P = [[[[3, 2], [999, 1]], [[2, 999], [4, 3]]],
     [[[2, 4], [3, 1]], [[1, 2], [999, 999]]],
     [[[1, 2], [1, 999]], [[3, 1], [999, 1]]]]
D = [[[999, 3, 1], [3, 999, 2], [1, 2, 999]],
     [[999, 2, 1], [2, 999, 4], [1, 4, 999]]]
F = [[[1, 2], [1, 2]],
     [[1, 2], [1]],
     [[1, 2], [1, 2]]]
M = [[[[1, 2], [2]], [[1], [1, 2]]],
     [[[1, 2], [1, 2]], [[1, 2], []]],
     [[[1, 2], [1]], [[1, 2], [2]]]]
N = [10, 15, 20] #每个工件的加工数量
AGV_state = [[0, 0], [0, 0]]
AGV_batter = [[30, 30], [30, 30]]
AGV_station = [[0, 0], [0, 0]]
AGV_capacity = 4
batter_unloaded = 1
batter_loaded = 2
P1 = [[[[2,2,3],[5,3,8],[8,3,5]],[[5,999,6],[999,5,2],[3,7,7]],[[6,3,6],[4,4,4],[2,7,999]],[[8,8,5],[3,999,6],[999,5,6]],[[999,999,2],[2,6,4],[8,3,5]],[[2,8,8],[2,6,999],[7,5,7]]],
     [[[6,8,6],[6,2,6],[999,2,3]],[[4,3,8],[3,7,8],[7,5,2]],[[8,999,2],[7,999,8],[7,6,8]],[[4,999,6],[8,8,6],[999,999,2]],[[999,7,3],[4,4,6],[3,8,4]]],
     [[[3,6,6],[6,2,5],[3,4,7]],[[8,5,2],[5,7,999],[4,8,2]],[[3,7,2],[2,4,7],[4,4,999]],[[999,999,999],[6,2,7],[7,999,2]],[[2,3,5],[5,2,5],[6,5,5]],[[7,999,6],[7,3,5],[7,7,2]],[[7,7,3],[4,999,999],[6,6,7]]],
     [[[5,999,3],[8,3,3],[8,7,7]],[[999,3,6],[7,2,2],[999,5,999]],[[7,2,2],[2,2,4],[6,5,8]],[[999,7,8],[7,5,3],[2,6,5]],[[5,7,8],[7,7,7],[5,4,8]]],
     [[[5,8,6],[5,2,2],[6,6,4]],[[2,6,999],[4,999,6],[4,999,6]],[[5,999,8],[6,2,999],[6,2,3]],[[7,2,3],[6,8,8],[5,8,7]],[[2,3,2],[999,2,8],[2,8,999]],[[2,8,999],[8,5,5],[3,999,999]]],
     [[[6,6,7],[3,3,8],[4,2,6]],[[999,7,8],[2,999,2],[6,6,6]],[[5,2,3],[5,4,999],[5,6,2]],[[4,999,3],[8,2,8],[7,5,6]],[[999,3,3],[999,7,8],[3,3,999]],[[2,5,999],[3,4,6],[3,2,2]],[[4,5,2],[6,6,6],[3,7,6]]]]
F1 = [[[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3]],
     [[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3]],
     [[1,2,3],[1,2,3],[1,2,3],[2,3],[1,2,3],[1,2,3],[1,2,3]],
     [[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3]],
     [[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3]],
     [[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3],[1,2,3]]]
M1 = [[[[1,2,3],[1,2,3],[1,2,3]],[[1,3],[2,3],[1,2,3]],[[1,2,3],[1,2,3],[1,2]],[[1,2,3],[1,3],[2,3]],[[3],[1,2,3],[1,2,3]],[[1,2,3],[1,2],[1,2,3]]],
     [[[1,2,3],[1,2,3],[2,3]],[[1,2,3],[1,2,3],[1,2,3]],[[1,3],[1,3],[1,2,3]],[[1,3],[1,2,3],[3]],[[2,3],[1,2,3],[1,2,3]]],
     [[[1,2,3],[1,2,3],[1,2,3]],[[1,2,3],[1,2],[1,2,3]],[[1,2,3],[1,2,3],[1,2]],[[],[1,2,3],[1,3]],[[1,2,3],[1,2,3],[1,2,3]],[[1,3],[1,2,3],[1,2,3]],[[1,2,3],[1],[1,2,3]]],
     [[[1,3],[1,2,3],[1,2,3]],[[2,3],[1,2,3],[2]],[[1,2,3],[1,2,3],[1,2,3]],[[2,3],[1,2,3],[1,2,3]],[[1,2,3],[1,2,3],[1,2,3]]],
     [[[1,2,3],[1,2,3],[1,2,3]],[[1,2],[1,3],[1,3]],[[1,3],[1,2],[1,2,3]],[[1,2,3],[1,2,3],[1,2,3]],[[1,2,3],[2,3],[1,2]],[[1,2],[1,2,3],[1]]],
     [[[1,2,3],[1,2,3],[1,2,3]],[[2,3],[1,3],[1,2,3]],[[1,2,3],[1,2],[1,2,3]],[[1,3],[1,2,3],[1,2,3]],[[2,3],[2,3],[1,2]],[[1,2],[1,2,3],[1,2,3]],[[1,2,3],[1,2,3],[1,2,3]]]]
D1 = [[[999,3,1,2],[3,999,2,1],[1,2,999,1],[2,1,1,999]],
     [[999,2,1,1],[2,999,2,2],[1,2,999,1.5],[1,2,1.5,999]],
     [[999,1,2,1],[1,999,1,3],[2,1,999,1.5],[1,3,1.5,999]]]
N1 = [20, 15, 10, 10, 13, 14]
AGV_state1 = [[0,0,0],[0,0,0],[0,0,0]]
AGV_batter1 = [[50,50,50],[50,50,50],[50,50,50]]
AGV_station1 = [[0,0,0],[0,0,0],[0,0,0]]
AGV_capacity1 = 4
batter_unloaded1 = 1
batter_loaded1 = 2

def getJob_operation(P):
    """
    根据P矩阵获取工件数和各工件的工序数
    返回：
    n: 总工件数
    m_job: 各工件对应的工序数列表（索引即工件编号）
    """
    n = len(P)  # 工件总数
    m_job = [len(job) for job in P]  # 各工件的工序数
    
    # 验证数据结构
    assert all(isinstance(job, list) for job in P), "P矩阵结构异常"
    assert n > 0, "P矩阵不能为空"
    
    return n, m_job



def check_factory(F):
    """
    检查每个工件的所有工序共同允许的生产工厂
    返回结构示例：
    {
        0: [1, 2],    # 工件0在所有工序共同允许的工厂
        1: [1],       # 工件1在所有工序共同允许的工厂
        2: [1, 2]     # 工件2在所有工序共同允许的工厂
    }
    """
    factory_dict = {}
    for j_idx, job in enumerate(F):
        # 初始化交集为第一个工序的允许工厂
        common_factories = None
        for step in job:
            # 当前工序允许的工厂（直接使用矩阵中的数值）
            current_factories = set(step) - {999}
            
            if common_factories is None:
                common_factories = current_factories
            else:
                common_factories &= current_factories
                
            if not common_factories:
                break
                
        assert common_factories, f"工件{j_idx+1}没有所有工序共同允许的工厂"
        factory_dict[j_idx+1] = sorted(common_factories)
        
    return factory_dict

# 统计工序频率
def get_most_processed_job(jobs):
    job_process_count = defaultdict(int)
    for job in set(jobs):
        job_process_count[job] = jobs.count(job)
    return max(job_process_count.items(), key=lambda x: x[1], default=(None, 0))
    
def initialization_OS(P):
    n = getJob_operation(P)[0]     # 工件总数
    m_job = getJob_operation(P)[1]   #各工件的工序数
    OS = []
    for job_id in range(n):
        OS.extend([job_id+1] * m_job[job_id])
    random.shuffle(OS)  # 随机打乱顺序
    return OS

def initialization_FS(P, F):
    n = getJob_operation(P)[0]     # 工件总数
    m_job = getJob_operation(P)[1]
    #print('m_job:',m_job)   #各工件的工序数
    FS = []
    factory_dict = check_factory(F)  # 获取每个工件的工厂
    factory_num = [len(factories) for _, factories in sorted(factory_dict.items())]  #统计每个工件允许生产的工厂数量
    # 获取按允许工厂数量排序的工件索引
    sorted_jobs = sorted(factory_dict.keys(), key=lambda x: len(factory_dict[x]))
    #print('sorted_jobs:',sorted_jobs)
    # 初始化工厂负载计数器
    all_factories = sorted({f for factories in factory_dict.values() for f in factories})
    factory_load = {f: 0 for f in set().union(*factory_dict.values())}
    for job in sorted(factory_dict.keys()):
        allowed_factories = factory_dict[job]
        # 选择当前负载最小的工厂
        if len(allowed_factories) == 1:
            selected = allowed_factories[0]
        else:
            selected = min(allowed_factories, key=lambda f: factory_load[f])
        factory_load[selected] += 1
        FS.extend([selected] * m_job[job-1])
    return FS

def initialization_LS(P, N):
    n, m_job = getJob_operation(P)
    total_ops = sum(m_job)
    LS = [0] * total_ops

    op_idx = 0
    for job in range(n):
        total = N[job]
        
        # 生成首道工序子批数
        mu = total / 2
        sigma = total / 4
        while True:
            sample = np.random.normal(mu, sigma)
            batch = int(round(max(1, min(total/3, sample))))
            if 1 <= batch <= total:
                break
        LS[op_idx] = batch
        
        # 处理后续工序
        for process in range(1, m_job[job]):
            rand = np.random.rand()
            prev_batch = LS[op_idx + process - 1]
            
            if rand < 0.2:
                LS[op_idx + process] = prev_batch
            elif 0.2 <= rand < 0.4:
                while True:
                    new_sample = np.random.normal(mu, sigma)
                    new_batch = int(round(max(2, min(total, new_sample)/3)))
                    if 1 <= new_batch <= total:
                        LS[op_idx + process] = new_batch
                        break
            else:
                # 获取加工时间（假设P[job][process]存储加工时间）
                prev_time = P[job][process-1]
                curr_time = P[job][process]
                
                if curr_time > prev_time:
                    LS[op_idx + process] = prev_batch + 1
                elif curr_time < prev_time:
                    LS[op_idx + process] = max(1, prev_batch - 1)
                else:
                    LS[op_idx + process] = prev_batch
        
        op_idx += m_job[job]

    return LS

def initialization_L(P, N, AGV_capacity, LS):
    n, m_job = getJob_operation(P)  # 获取工件数和各工件的工序
    L =[]
    op_idx = 0
    for job_idx in range(len(m_job)):
        job_sublots = []
        total_ops = m_job[job_idx]
        quantity = N[job_idx]
        
        for _ in range(total_ops):
            sublot_num = LS[op_idx]
            #print('sublot_num:',sublot_num)
            r = random.uniform(0, 1)
            
            if r <= 0.3:  # AGV容量策略
                new_sublot_num = math.ceil(quantity / AGV_capacity)
                LS[op_idx] = new_sublot_num
                sizes = [AGV_capacity] * (new_sublot_num - 1)
                sizes.append(quantity - AGV_capacity*(new_sublot_num-1))
                #print('sizes:',sizes)
                
            elif 0.3 < r <= 0.7:  # 随机分配
                sizes = (np.random.dirichlet(np.ones(sublot_num)*10) * quantity).astype(int)
                sizes = np.clip(sizes, 1, None)  # 确保最小值1
                sizes[-1] = quantity - sum(sizes[:-1])
                sizes[-1] = max(sizes[-1], 1)
                
                # 最终校验
                if sum(sizes) != quantity:
                    diff = quantity - sum(sizes)
                    sizes[-1] += diff
                #print('sizes:',sizes)
                
            else:  # 均匀分配
                base = int(quantity // sublot_num)
                remainder = int(quantity % sublot_num)
                sizes = [base + 1] * remainder + [base] * (sublot_num - remainder)
                #print('sizes:',sizes)
                
            # 类型转换保证Python原生int
            sizes = [int(s) for s in sizes]
            job_sublots.append(sizes)
            op_idx += 1
            L.append(sizes)
    return LS, L

def initialization_MS(P, M, LS, L, FS, OS):
    n, m_job = getJob_operation(P)  # 获取工件数和各工件的工序
    MS = [0] * len(OS)
    #print('MS:',MS)
    job_progress = {}  # 记录各工件当前工序索引
    machine_status = defaultdict(list)  # 键改为(factory, machine)
    prev_machine = {} # 各工件上一工序使用的机器 
    job_counter = {job: 0 for job in set(OS)}   # 初始化工序计数器
    for op_idx, job in enumerate(OS):    
        job_counter[job] += 1
        current_step = job_counter[job]
        #job是工件编号，current_step是工件的工序
        factory_idx = sum(m_job[:job-1]) + current_step -1  # 对应工件工序在FS MS LS中的索引
        #print('factory_idx:',factory_idx)
        factory = FS[factory_idx]
        #print('工件工序工厂：', job,current_step,factory)
        available_machines = M[job - 1][current_step - 1][factory - 1]  # 获取允许的机器 
        #print('available_machines:',available_machines) 
        
        
        if current_step == 1:  # 首道工序
            # 选择最早空闲的机器
            machine = min(available_machines, key=lambda m: machine_status[(factory, m)] if machine_status[(factory, m)] else 0)
            #print('machine:',machine)
            #print('machine_status:',machine_status)
            start_time = machine_status[(factory, machine)] if machine_status[(factory, machine)] else 0
            process_time_unit = P[job - 1][current_step - 1][factory - 1][machine - 1]
            sub_lot = L[factory_idx]
            quantity = sum(sub_lot)
            process_time = process_time_unit * quantity
            machine_status[(factory, machine)] = start_time + process_time
            #print('machine_status:',machine_status)
            machine_index = available_machines.index(machine)
            MS[factory_idx] = machine_index + 1
        else:
            prev_factory = factory   # 前一工序的加工工厂
            prev_machine_idx = MS[factory_idx-1]  # 前一工序的加工机器编码
            #print('prev_machine_idx:',prev_machine_idx)
            prev_machine = M[job - 1][current_step - 2][factory - 1][prev_machine_idx-1] #前一工序的加工机器
            curr_ls = LS[factory_idx]
            prev_ls = LS[factory_idx - 1]
            r = random.uniform(0, 1)
            if curr_ls >= prev_ls:
                machine = min(available_machines, key=lambda m: machine_status[(factory, m)] if machine_status[(factory, m)] else 0)
                #print('machine:',machine)
                if machine == prev_machine:
                    start_time = machine_status[(factory, machine)] if machine_status[(factory, machine)] else 0
                    process_time_unit = P[job - 1][current_step - 1][factory - 1][machine - 1]
                    sub_lot = L[factory_idx]
                    quantity = sum(sub_lot)
                    process_time = process_time_unit * quantity
                    machine_status[(factory, machine)] = start_time + process_time
                    #print('machine_status:',machine_status)
                    machine_index = available_machines.index(machine)
                    MS[factory_idx] = machine_index + 1
                else:
                    sub_lot = L[factory_idx]
                    prev_end_time = machine_status[(prev_factory, prev_machine)]
                    #sub_num = LS[factory_idx]
                    finnal_sub = sub_lot[-1]
                    prev_process_time_unit = P[job - 1][current_step - 2][prev_factory - 1][prev_machine - 1]
                    start_time1 = prev_end_time - prev_process_time_unit * finnal_sub
                    start_time = max(start_time1, machine_status[(factory, machine)] if machine_status[(factory, machine)] else 0)
                    process_time_unit = P[job - 1][current_step - 1][factory - 1][machine - 1]
                    sub_lot = L[factory_idx]
                    quantity = sum(sub_lot)
                    process_time = process_time_unit * quantity
                    machine_status[(factory, machine)] = start_time + process_time
                    #print('machine_status:',machine_status)
                    machine_index = available_machines.index(machine)
                    MS[factory_idx] = machine_index + 1
            else:
                if prev_machine in available_machines and r >= 1:  # 前一工序的机器在当前工序的允许机器中
                    machine = prev_machine
                    #print('machine:',machine)
                    start_time = machine_status[(factory, machine)] if machine_status[(factory, machine)] else 0
                    process_time_unit = P[job - 1][current_step - 1][factory - 1][machine - 1]
                    sub_lot = L[factory_idx]
                    quantity = sum(sub_lot)
                    process_time = process_time_unit * quantity
                    machine_status[(factory, machine)] = start_time + process_time
                    #print('machine_status:',machine_status)
                    machine_index = available_machines.index(machine)
                    MS[factory_idx] = machine_index + 1
                else:
                    machine = min(available_machines, key=lambda m: machine_status[(factory, m)] if machine_status[(factory, m)] else 0)
                    #print('machine:',machine)
                    sub_lot = L[factory_idx]
                    prev_end_time = machine_status[(prev_factory, prev_machine)]
                    #sub_num = LS[factory_idx]
                    finnal_sub = sub_lot[-1]
                    prev_process_time_unit = P[job - 1][current_step - 2][prev_factory - 1][prev_machine - 1]
                    start_time1 = prev_end_time - prev_process_time_unit * finnal_sub
                    start_time = max(start_time1, machine_status[(factory, machine)] if machine_status[(factory, machine)] else 0)
                    process_time_unit = P[job - 1][current_step - 1][factory - 1][machine - 1]
                    sub_lot = L[factory_idx]
                    quantity = sum(sub_lot)
                    process_time = process_time_unit * quantity
                    machine_status[(factory, machine)] = start_time + process_time
                    #print('machine_status:',machine_status)
                    machine_index = available_machines.index(machine)
                    MS[factory_idx] = machine_index + 1
    
    return MS


# 获取各工厂最大加工时间

def check_load_banlance(m_schedule, OS, FS, MS, LS, L, P, AGV_batter, AGV_station, AGV_state, AGV_capacity, D, M):
    n = getJob_operation(P1)[0]     # 工件总数
    m_job = getJob_operation(P1)[1]
    #print('m_job:',m_job)   #各工件的工序数
    factory_max_times = {
        factory: max(entry[3] for entry in m_schedule if entry[0] == factory)
        for factory in set(entry[0] for entry in m_schedule)
    }
    #print('factory_max_times:',factory_max_times)
    # 计算各工厂最大加工时间的极差
    max_factory = max(factory_max_times, key=lambda k: factory_max_times[k])
    makespan = max_factory
    min_factory = min(factory_max_times, key=lambda k: factory_max_times[k])
    max_time = factory_max_times[max_factory]
    min_time = factory_max_times[min_factory]
    time_difference = max_time - min_time

    if time_difference >= 50:  # 当时间差大于10时继
        FS_new = FS
        max_factory_jobs = [entry[4] for entry in m_schedule if entry[0] == max_factory]
        min_factory_jobs = [entry[4] for entry in m_schedule if entry[0] == min_factory]
        max_job, max_processes = get_most_processed_job(max_factory_jobs)
        min_job, min_processes = get_most_processed_job(min_factory_jobs)
        #print(f"工厂{max_factory} 最多工序工件: {max_job} (共{max_processes}道工序)")
        #print(f"工厂{min_factory} 最多工序工件: {min_job} (共{min_processes}道工序)")

        prev_max_sum = sum(m_job[:max_job-1])
        prev_min_sum = sum(m_job[:min_job-1])
        max_job_op = m_job[max_job-1]
        min_job_op = m_job[min_job-1]
        #print(f"Max工序前总和: {prev_max_sum}, Max工序值: {max_job_op} ")
        #print(f"Min工序前总和: {prev_min_sum}, Min工序值: {min_job_op} ")
        FS_new[prev_max_sum : prev_max_sum + max_job_op] = [min_factory] * max_job_op
        FS_new[prev_min_sum : prev_min_sum + min_job_op] = [max_factory] * min_job_op
        #print('FS:', FS)
        MS_new = initialization_MS(P, M, LS, L, FS_new, OS)
        #print('MS_new:',MS_new)
        new_schedule = decode(OS, FS_new, MS_new, LS, L, P, AGV_batter, AGV_station, AGV_state, AGV_capacity1, D, M)
        new_m_schedule = new_schedule[1]  # 提取机器调度记录
        new_factory_max_times = {
            factory: max(entry[3] for entry in new_m_schedule if entry[0] == factory)
            for factory in set(entry[0] for entry in new_m_schedule)
        }
        new_makespan = max(new_factory_max_times, key=lambda k: factory_max_times[k])
        if new_makespan < makespan:
            FS = FS_new
            MS = MS_new
            print(1)
            #print('MS:',MS)
        return FS,MS
    else:
        return FS,MS
'''
OS = initialization_OS(P1)
print('OS:',OS)
FS = initialization_FS(P1, F1)
print('FS:',FS)
LS_1 = initialization_LS(P1, N1)
#print('LS_1:',LS_1)
LS = initialization_L(P1, N1, AGV_capacity1, LS_1)[0]
L = initialization_L(P1, N1, AGV_capacity, LS_1)[1]
print('LS:',LS)
print('L:',L)
MS = initialization_MS(P1, M1, LS, L, FS, OS)
print('MS:',MS)
'''

def initialization_FS1(P, F):
    n = getJob_operation(P)[0]     # 工件总数
    m_job = getJob_operation(P)[1]
    #print('m_job:',m_job)   #各工件的工序数
    FS = []
    factory_dict = check_factory(F)  # 获取每个工件的工厂
    factory_num = [len(factories) for _, factories in sorted(factory_dict.items())]  #统计每个工件允许生产的工厂数量
    # 获取按允许工厂数量排序的工件索引
    sorted_jobs = sorted(factory_dict.keys(), key=lambda x: len(factory_dict[x]))
    #print('sorted_jobs:',sorted_jobs)
    # 初始化工厂负载计数器
    all_factories = sorted({f for factories in factory_dict.values() for f in factories})
    factory_load = {f: 0 for f in set().union(*factory_dict.values())}
    for job in sorted(factory_dict.keys()):
        allowed_factories = factory_dict[job]
        # 选择当前负载最小的工厂
        if len(allowed_factories) == 1:
            selected = allowed_factories[0]
        else:
            selected = random.choices(allowed_factories)[0]
        factory_load[selected] += 1
        FS.extend([selected] * m_job[job-1])
    return FS


def initialization(P, F, N ,AGV_state, AGV_batter, AGV_station, AGV_capacity, D, M, pop_num):
    pop = []
    for _ in range(pop_num):
        OS = initialization_OS(P)
        FS = initialization_FS1(P, F)
        LS_1 = initialization_LS(P, N)
        LS = initialization_L(P, N, AGV_capacity, LS_1)[0]
        L = initialization_L(P, N, AGV_capacity, LS_1)[1]
        MS = initialization_MS(P, M, LS, L, FS, OS)
        individual = [OS, FS, MS, LS, L]
        pop.append(individual)
    print('pop:',pop)
    return pop
    

'''
schedule = decode(OS, FS, MS, LS, L, P1, AGV_batter1, AGV_station1, AGV_state1, AGV_capacity1, D1, M1)
agv_schedule = schedule[0]  # 提取AGV调度记录
m_schedule = schedule[1]  # 提取机器调度记录
plot_gantt(agv_schedule, m_schedule)
'''


'''
new_FM = check_load_banlance(m_schedule, OS, FS, MS, LS, L, P1, AGV_batter1, AGV_station1, AGV_state1, AGV_capacity1, D1, M1)
#print('new_FM:',new_FM)
FS = new_FM[0]
MS = new_FM[1]
print('FS:',FS)
print('MS:',MS)
schedule = decode(OS, FS, MS, LS, L, P1, AGV_batter1, AGV_station1, AGV_state1, AGV_capacity1, D1, M1)
agv_schedule = schedule[0]  # 提取AGV调度记录
m_schedule = schedule[1]  # 提取机器调度记录
plot_gantt(agv_schedule, m_schedule)
'''
#a = initialization(P1, F1, N1,AGV_state1, AGV_batter1, AGV_station1, AGV_capacity1, D1, M1, 1)