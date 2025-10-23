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
import decode
import initialization

P = [[[[2,2,3],[5,3,8],[8,3,5]],[[5,999,6],[999,5,2],[3,7,7]],[[6,3,6],[4,4,4],[2,7,999]],[[8,8,5],[3,999,6],[999,5,6]],[[999,999,2],[2,6,4],[8,3,5]],[[2,8,8],[2,6,999],[7,5,7]]],
     [[[6,8,6],[6,2,6],[999,2,3]],[[4,3,8],[3,7,8],[7,5,2]],[[8,999,2],[7,999,8],[7,6,8]],[[4,999,6],[8,8,6],[999,999,2]],[[999,7,3],[4,4,6],[3,8,4]]],
     [[[3,6,6],[6,2,5],[3,4,7]],[[8,5,2],[5,7,999],[4,8,2]],[[3,7,2],[2,4,7],[4,4,999]],[[999,999,999],[6,2,7],[7,999,2]],[[2,3,5],[5,2,5],[6,5,5]],[[7,999,6],[7,3,5],[7,7,2]],[[7,7,3],[4,999,999],[6,6,7]]],
     [[[5,999,3],[8,3,3],[8,7,7]],[[999,3,6],[7,2,2],[999,5,999]],[[7,2,2],[2,2,4],[6,5,8]],[[999,7,8],[7,5,3],[2,6,5]],[[5,7,8],[7,7,7],[5,4,8]]],
     [[[5,8,6],[5,2,2],[6,6,4]],[[2,6,999],[4,999,6],[4,999,6]],[[5,999,8],[6,2,999],[6,2,3]],[[7,2,3],[6,8,8],[5,8,7]],[[2,3,2],[999,2,8],[2,8,999]],[[2,8,999],[8,5,5],[3,999,999]]],
     [[[6,6,7],[3,3,8],[4,2,6]],[[999,7,8],[2,999,2],[6,6,6]],[[5,2,3],[5,4,999],[5,6,2]],[[4,999,3],[8,2,8],[7,5,6]],[[999,3,3],[999,7,8],[3,3,999]],[[2,5,999],[3,4,6],[3,2,2]],[[4,5,2],[6,6,6],[3,7,6]]]]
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
AGV_state = [[0,0,0],[0,0,0],[0,0,0]]
AGV_batter = [[50,50,50],[50,50,50],[50,50,50]]
AGV_station = [[0,0,0],[0,0,0],[0,0,0]]
AGV_capacity = 4
batter_unloaded = 1
batter_loaded = 2



OS = [1,3,6,2,4,3,1,5,6,4,1,2,6,4,5,3,1,5,6,1,3,6,4,3,2,4,6,5,1,2,5,2,3,6,3,5]
FS = [1,1,1,1,1,1,3,3,3,3,3,2,2,2,2,2,2,2,1,1,1,1,1,2,2,2,2,2,2,3,3,3,3,3,3,3]
MS = [2,1,2,3,1,1,2,3,1,1,3,2,1,2,2,1,2,1,2,2,1,2,1,2,1,2,3,1,2,2,3,3,2,1,2,3]
LS = [3,2,3,4,2,5,4,3,3,4,3,2,4,4,3,5,2,3,4,3,5,3,4,6,5,4,4,4,5,3,3,4,5,4,3,3]
L = [[3,3,4],[4,6],[3,4,3],[2,3,2,3],[5,5],[2,3,2,1,2],
     [3,3,2,2],[2,4,4],[4,2,2],[2,4,1,3],[4,2,4],
     [3,7],[2,3,4,1],[3,4,2,1],[3,2,5],[2,1,4,2,1],[5,5],[2,5,3],
     [2,3,3,2],[4,4,3],[2,2,2,2,2],[3,5,2],[2,4,3,1],
     [1,2,1,2,1,3],[2,2,2,2,2],[2,3,3,2],[3,3,1,3],[1,3,4,2],[1,3,3,2,1],
     [3,3,4],[4,4,2],[3,3,2,2],[3,3,1,1,2],[2,2,3,3],[4,3,3],[3,5,2]]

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

def crossover_OS(P1,P2):
    seen = set()
    unique_elements = [x for x in P1 if not (x in seen or seen.add(x))]
    n = len(unique_elements)
    n_Jest_1 = random.randint(1, n-1)
    n_Jest_2 = n - n_Jest_1
    Jest_1 = random.sample(unique_elements, n_Jest_1) if unique_elements else []
    Jest_2 = [element for element in unique_elements if element not in Jest_1]
    C1_1 = [element if element in Jest_1 else None for element in P1]
    C2_1 = [element if element in Jest_2 else None for element in P2]
    # 过滤并填充C2_1非空元素
    filtered_C2 = [elem for elem in C2_1 if elem is not None]
    C2_iter = iter(filtered_C2)
    C1 = []
    for x in C1_1:
        if x is None:
            try:
                C1.append(next(C2_iter))
            except StopIteration:
                C1.append(None)  # 保留未填充的空位
        else:
            C1.append(x)

    filtered_C1 = [elem for elem in C1_1 if elem is not None]
    C1_iter = iter(filtered_C1)
    C2 = []
    for x in C2_1:
        if x is None:
            try:
                C2.append(next(C1_iter))
            except StopIteration:
                C2.append(None)  # 保留未填充的空位
        else:
            C2.append(x)
    return C1,C2

def mutation_OS(P):
    r = random.uniform(0,1)
    n = len(P)
    if r <= 0.2:
        d1_1 = random.randint(0,n-1)
        d1_2 = random.randint(0,n-1)
        while d1_1 == d1_2:
            d1_2 = random.randint(0,n-1)
        P[d1_1],P[d1_2] = P[d1_2],P[d1_1]
    #elif r <= 0.9:
        #d2 = random.sample(range(0, n-1), 4)
        #P[[d2[0]],P[d2[1]]],P[[d2[2]],P[d2[3]]] = P[[d2[2]],P[d2[3]]],P[[d2[0]],P[d2[1]]]
    else:
        d3 = random.randint(0,n-1)
        P[d3:],P[:d3] = P[:d3],P[d3:]
    return P

def reduce_fs_by_job(m_job, FS):
    """
    根据工序数量缩减FS矩阵中的重复元素
    参数:
        m_job: 各工件工序数列表
        FS1: 原始工厂分配矩阵
    返回:
        new_FS: 元素数量等于工件总数的去重矩阵
    """
    new_FS = []
    index = 0
    
    # 遍历每个工件的工序数
    for job_count in m_job:
        # 获取当前工件的所有工序元素
        job_elements = FS[index:index+job_count]
        
        # 保留顺序去重
        seen = set()
        unique_elements = [x for x in job_elements if not (x in seen or seen.add(x))]
        
        # 添加首个唯一元素作为代表
        if unique_elements:
            new_FS.append(unique_elements[0])
        
        index += job_count
    
    print(f'原始元素数: {len(FS1)} → 缩减后: {len(new_FS)}')
    return new_FS

def expand_fs_by_job(m_job, new_FS):
    """
    将缩减后的工厂分配矩阵扩展回原始格式
    参数:
        m_job: 各工件工序数列表
        new_FS: 缩减后的工厂分配矩阵
    返回:
        expanded_FS: 扩展后的完整工厂分配序列
    """
    assert len(new_FS) == len(m_job), "工件数量不匹配"
    
    expanded_FS = []
    for job_idx, (process_num, factory) in enumerate(zip(m_job, new_FS)):
        # 每个工件的工序数扩展
        expanded_FS.extend([factory] * process_num)
        
        # 调试输出
        #print(f'工件{job_idx+1}: 工序数{process_num} → 工厂{factory}')    
    
    #print(f'扩展后元素总数: {len(expanded_FS)}')
    return expanded_FS

def update_MS(P, M, LS, L, FS, MS, job, m_job):
    """
    用于FS修改后MS的更新, 只更新FS发生变化的部分
    """
    updated_MS = MS.copy()
    sum_before = sum(m_job[:job-1])
    #print('sum_before:',sum_before)
    update_start = sum_before   #MS更新的起始位置
    update_end = update_start + m_job[job-1]   #MS更新的结束位置
    machine_status = defaultdict(list)  # 键改为(factory, machine)
    prev_machine = {} # 各工件上一工序使用的机器 
    #job_counter = {job: 0 for job in set(OS)}   # 初始化工序计数器
    for i in range(m_job[job-1]):    
        i += 1  #循环从1开始，对应工件的加工工序
        current_step = i #current_step是当前加工工件工序的变量名
        #job是工件编号，current_step是工件的工序
        factory_idx = sum_before + current_step -1  # 对应工件工序在FS MS LS中的索引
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
            #print('factory_idx:',factory_idx)
            sub_lot = L[factory_idx]
            #print('L:',L)
            #print('sub_lot:',sub_lot)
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


def crossover_FS(P, M, LS1, L1, FS1, MS1, LS2, L2, FS2, MS2):
    job_num = getJob_operation(P)[0]
    job_op_num = getJob_operation(P)[1]
    reduce_FS1 = reduce_fs_by_job(job_op_num, FS1)
    reduce_FS2 = reduce_fs_by_job(job_op_num, FS2)
    print(f'FS1: {reduce_FS1}')
    print(f'FS2: {reduce_FS2}')
    # 查找所有互补元素对
    complementary_pairs = []
    for i in range(len(reduce_FS1)):
        for j in range(i+1, len(reduce_FS2)):
            if reduce_FS1[i] == reduce_FS2[j] and reduce_FS2[i] == reduce_FS1[j]:
                complementary_pairs.append( (i, j) )
                #print(f'发现互补对 位置{i}和{j}: FS1[{i}]={FS1[i]}⇄FS2[{j}]={FS2[j]}')
    n = len(complementary_pairs)   #互补对的个数
    print(f'找到 {n} 组互补元素对')
    if n == 0 :
        print('没有互补元素对')
        return FS1,FS2,MS1,MS2
    else:
        # 随机选择互补元素对
        selected_pair = random.choices(complementary_pairs)[0]
        # 执行交叉交换
        i, j = selected_pair
        reduce_FS1[i], reduce_FS1[j] = reduce_FS1[j], reduce_FS1[i]
        reduce_FS2[i], reduce_FS2[j] = reduce_FS2[j], reduce_FS2[i]
        print(f'候选互补对: {complementary_pairs}')
        print(f'最终选择: 位置{selected_pair}')
        print(f'交叉后缩减FS1: {reduce_FS1}')
        print(f'交叉后缩减FS2: {reduce_FS2}')
        crossover_job1 = selected_pair[0] + 1   #发生交叉的第一个工件号
        crossover_job2 = selected_pair[1] + 1   #发生交叉的第二工件号
        #print(f'发生交叉的工件号：{crossover_job1}和{crossover_job2}')】
        new_FS1 = expand_fs_by_job(job_op_num, reduce_FS1)   #交叉后的FS1扩展为原格式
        new_FS2 = expand_fs_by_job(job_op_num, reduce_FS2)   #交叉后的FS2扩展为原格式
        print(f'交叉后FS1: {new_FS1}')
        print(f'交叉后FS2: {new_FS2}')
        new_MS1_1 = update_MS(P, M, LS1, L1, new_FS1, MS1, crossover_job1, job_op_num)#交叉后的对于第一个工件MS1更新
        new_MS1 = update_MS(P, M, LS1, L1, new_FS1, new_MS1_1, crossover_job2, job_op_num)   #交叉后的MS1更新
        new_MS2_1 = update_MS(P, M, LS2, L2, new_FS2, MS2, crossover_job1, job_op_num)#交叉后对于第一个工件MS2更新
        new_MS2 = update_MS(P, M, LS2, L2, new_FS2, new_MS2_1, crossover_job2, job_op_num)   #交叉后的MS2更新
        print(f'交叉后MS1: {new_MS1}')
        print(f'交叉后MS2: {new_MS2}')
        return new_FS1,new_FS2,new_MS1,new_MS2

def mutation_FS(P, M, LS, L, FS, MS):
    job_num = getJob_operation(P)[0]
    job_op_num = getJob_operation(P)[1]
    reduce_FS = reduce_fs_by_job(job_op_num, FS)
    print('reduce_FS:',reduce_FS)
    factory_counts = {}
    for factory in reduce_FS:
        if factory in factory_counts:
            factory_counts[factory] += 1
        else:
            factory_counts[factory] = 1
    print('工厂数量：',factory_counts)
    powered_values = [max(count**2, 0.001) for count in factory_counts.values()]  #计算幂次放大后的权重
    total = sum(powered_values)  #计算总权重
    weights = [v/total for v in powered_values]  #计算标准选择概率
    print('标准选择概率：',weights)
    factories = list(factory_counts.keys())
    print('工厂：',factories)
    selected_factory = random.choices(factories, weights=weights, k=1)[0]
    # 调试输出
    print(f'[幂次放大] 幂值: {2} | 原加工数: {factory_counts}')
    print(f'放大后值: {[round(v,3) for v in powered_values]}')
    print(f'最终概率: {[round(w,3) for w in weights]}')
    print(f'选中工厂: {selected_factory}')
    #在选择的工厂中随机选择一个机器
    indices = [i for i, fac in enumerate(reduce_FS) if fac == selected_factory]
    if not indices:
        raise ValueError(f"工厂{selected_factory}在reduce_FS中不存在")
    selected_index = random.choice(indices)
    selected_job = selected_index + 1  # 选中变异的工件编号
    print('selected_job:',selected_job)
    factory_dict = initialization.check_factory(F)
    print('factory_dict:',factory_dict)
    allowed_factories = factory_dict[selected_job]
    #allowed_factories.remove(selected_factory)  # 在候选工厂中移除变异前加工的工厂
    factory_count = len(allowed_factories)
    # 调试输出
    print(f"工件{selected_job}可选工厂数: {factory_count}")
    print(f"候选工厂列表: {allowed_factories}")
    if factory_count:
        mutation_factory = random.choices(allowed_factories)[0]
        # 调试输出
        print(f"最终选择: 工厂{mutation_factory}")
        reduce_FS[selected_index] = mutation_factory
        print('reduce_FS:',reduce_FS)
        new_FS = expand_fs_by_job(job_op_num, reduce_FS)
        new_MS = update_MS(P, M, LS, L, new_FS, MS, selected_job, job_op_num)
        return new_FS, new_MS
    else:
        return FS, MS

def mutation_MS(MS, FS, P, M):
     job_num = getJob_operation(P)[0]
     job_op_num = getJob_operation(P)[1]
     #print('job_op_num:',job_op_num)
     MS_length = len(MS)
     #print('MS_length:',MS_length)
     select_op = random.randint(1, MS_length)  # 随机选择对MS进行变异的工序
     #print('mutation_op:',select_op)
     mutation_position = select_op - 1  # MS进行变异的位置
     print('mutation_position:',mutation_position) 
     #selected_machine = MS[mutation_position]  # 获取变异位置的机器编号
     accumulated = 0
     for job_id, op_num in enumerate(job_op_num):
          if mutation_position < accumulated + op_num:
               op_id = mutation_position - accumulated
               print(f"位置{mutation_position}对应: 工件{job_id+1} 工序{op_id+1}")
               break
          accumulated += op_num
     mutation_job = job_id + 1  # 变异的工件编号
     mutation_op = op_id + 1  # 变异的工序编号
     selected_factory = FS[mutation_position]  # 获取变异位置的工厂编号
     print('selected_factory:',selected_factory)
     machine_options_now = M[job_id][op_id][selected_factory - 1]
     selected_machine = machine_options_now[MS[mutation_position] - 1]
     allowed_machines = machine_options_now # 获取所有允许的机器
     #allowed_machines.remove(selected_machine)
     print('allowed_machines:',allowed_machines)
     allowed_machines_num = len(allowed_machines)  # 允许的机器数量
     #print('allowed_machines_num:',allowed_machines_num)
     if allowed_machines_num:  # 如果有允许的机器
          selected_machine = random.choices(allowed_machines)[0]  #随机选择机器
          #print('selected_machine:',selected_machine)
          machine_position = machine_options_now.index(selected_machine)
          MS[mutation_position] = machine_position + 1  # 更新MS
          #print('MS:',MS)
          return MS
     else:  # 如果没有允许的机器
          print('No allowed machines for mutation')
          return MS

def calculate_makespan(m_schedule):
    factory_max_times = {
        factory: max(entry[3] for entry in m_schedule if entry[0] == factory)
        for factory in set(entry[0] for entry in m_schedule)
    }
    #print('factory_max_times:',factory_max_times)
    critical_factory = max(factory_max_times, key=lambda k: factory_max_times[k])
    makespan = factory_max_times[critical_factory]
    return makespan
    
def calculate_fitness(makespan):
    '''
    计算适应度,计算pop中所有makespan的最大值
    '''
    fitness = -makespan
    return fitness

def binary_tournament_selection(pop):
     # 随机选择两个不同的个体索引  返回参数为个体在pop中的位置索引
    idx1 = random.randint(0, len(pop)-1)
    idx2 = random.randint(0, len(pop)-1)
    while idx1 == idx2:  # 确保两个个体不同
        idx2 = random.randint(0, len(pop)-1)
    m_schedule_idx1 = decode.decode(pop[idx1][0], pop[idx1][1], pop[idx1][2], pop[idx1][3], pop[idx1][4], P, AGV_batter, AGV_station, AGV_state, AGV_capacity, D, M)[0]
    m_schedule_idx2 = decode.decode(pop[idx2][0], pop[idx2][1], pop[idx2][2], pop[idx2][3], pop[idx2][4], P, AGV_batter, AGV_station, AGV_state, AGV_capacity, D, M)[0]
    makespan_idx1 = calculate_makespan(m_schedule_idx1)
    makespan_idx2 = calculate_makespan(m_schedule_idx2)
    fitness_idx1 = calculate_fitness(makespan_idx1)
    fitness_idx2 = calculate_fitness(makespan_idx2)
    if fitness_idx1 > fitness_idx2:  # 选择适应度较高的个体
        return idx1
    else:
        return idx2

'''
def find_critical_path(m_schedule, agv_schedule):
    # 初始化关键路径
    critical_path = []
    factory_max_times = {
        factory: max(entry[3] for entry in m_schedule if entry[0] == factory)
        for factory in set(entry[0] for entry in m_schedule)
    }
    print('factory_max_times:',factory_max_times)
    critical_factory = max(factory_max_times, key=lambda k: factory_max_times[k])
    makespan = factory_max_times[critical_factory]
    #print('makespan:',makespan)
'''