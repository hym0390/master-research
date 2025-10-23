from email.policy import default
import numpy as np

import random

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.colors import ListedColormap
'''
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
'''
#AGV_capacity = 4
def find_inner_position(nested_list, outer_index, target):
    """
    查找目标对象在指定内列表中的位置（列号）。

    参数:
        nested_list (list): 嵌套列表。
        outer_index (int): 指定的内列表索引位置。
        target: 要查找的对象。

    返回:
        int: 目标对象在内列表中的位置（列号），如果未找到则返回 -1。
    """
    try:
        # 访问指定内列表并获取目标对象位置
        return nested_list[outer_index].index(target)
    except ValueError:
        # 如果对象不在内列表中，返回 -1
        return -1


def filter_by_range(data, min_val, max_val):
    """
    筛选列表中处于指定范围内的元素。

    参数:
        data (list): 要筛选的列表。
        min_val (int/float): 范围的下限。
        max_val (int/float): 范围的上限。

    返回:
        list: 满足条件的元素组成的新列表。
    """
    return [x for x in data if min_val <= x <= max_val]


def AGV_choice(AGV_batter, AGV_station, AGV_capacity, F, D, M, L_num, agv_timeline, operation_starttime, charge_events=None):
    """AGV调度决策函数
    参数：
        F - 目标工厂编号（1-based）
        M - 目标机器编号
        O_num - 运输工件数量
    返回值：AGV编号和可以调度时间
    """
    # 获取当前工厂数据（转换为0-based索引）
    factory_idx = F - 1
    # AGV_state_now = AGV_state[factory_idx]
    AGV_batter_now = AGV_batter[factory_idx]
    AGV_station_now = AGV_station[factory_idx]  # 获取当前AGV所在的位置
    # print("AGV_station_now:", AGV_station_now)
    # print("M:", M)
    # 统计空闲AGV数量
    # free_agvs = [i for i, s in enumerate(AGV_state_now) if s == 0]
    # free_count = len(free_agvs)
    # 统计可用AGV个数
    valid_agvs = []
    for agv_idx in range(len(AGV_batter_now)):
        agv_id = (F, agv_idx + 1)
        agv_end = agv_timeline.get(agv_id, 0)
        if agv_end <= operation_starttime and AGV_batter_now[agv_idx] >= 12:
            valid_agvs.append(agv_idx)
    free_count = len(valid_agvs)
    # 计算需要AGV的数量
    required_agv = (L_num + AGV_capacity - 1) // AGV_capacity
    if free_count > required_agv:
        candidates = []
        selected_with_time = []
        for agv_idx in valid_agvs:
            distance = D[factory_idx][AGV_station_now[agv_idx]][M]
            # print("distance:", distance)
            current_station = AGV_station_now[agv_idx]
            candidates.append((agv_idx, distance))
        # 按距离进行升序排序，若距离相同，按电量降序排序
        candidates.sort(key=lambda x: (x[1], -AGV_batter_now[x[0]]))
        for agv_idx, distance in candidates[:required_agv]:
            agv_id = (F, agv_idx + 1)
            start_time = max(agv_timeline.get(agv_id, 0), operation_starttime)
            selected_with_time.append((agv_idx + 1, AGV_station_now[agv_idx], start_time, AGV_batter_now[agv_idx]))
        return selected_with_time
    elif free_count <= required_agv:
        selected = []
        remaining = required_agv
        # 选择目前空闲的所有AGV
        for agv_idx in valid_agvs[:remaining]:
            selected.append(agv_idx)
            remaining -= 1
        while remaining > 0:
            next_agv = min([(i, agv_timeline.get((F, i + 1), 0))
                            for i in range(len(AGV_batter_now)) if i not in selected], key=lambda x: x[1], default=None)
            if not next_agv:
                break
            agv_idx, agv_end = next_agv
            if AGV_batter_now[agv_idx] < 12:
                current_station = AGV_station_now[agv_idx]
                return_distance = D[factory_idx][AGV_station_now[agv_idx]][0]
                # print("return_distance:", return_distance)
                charge_time = return_distance + 3
                charge_events.append({
                    'factory': F,
                    'agv_id': agv_idx + 1,
                    'start_station': current_station,
                    'end_station': 0,
                    'start_time': agv_end,
                    'move_end': agv_end + return_distance,
                    'charge_start': agv_end + return_distance,
                    'charge_end': agv_end + return_distance + 3
                })

                agv_timeline[(F, agv_idx + 1)] = agv_end + charge_time
                AGV_batter_now[agv_idx] = 50
                AGV_station_now[agv_idx] = 0
            else:
                selected.append(agv_idx)
                remaining -= 1
        result = []
        for agv_idx in selected:
            agv_id = (F, agv_idx + 1)
            start_time = max(agv_timeline.get(agv_id, 0), operation_starttime)
            distance = D[factory_idx][AGV_station_now[agv_idx]][M]
            # print("distance:", distance)
            result.append((agv_idx + 1, AGV_station_now[agv_idx], start_time, AGV_batter_now[agv_idx]))
        return result


# ... 保留原有变量定义 ...

def decode(OS, FS, MS, LS, L, P, AGV_batter, AGV_station, AGV_state, AGV_capacity, D, M):
    """调度方案解码函数
    返回：{(工件, 工序): (工厂, 机器)}
    """
    schedule = {}  # 初始化工厂、机器调字典
    machine_timeline = {}  # 初始化机器时间轴
    agv_timeline = {}  # 初始化AGV时间轴
    AGV_batter_now = AGV_batter  # 记录当前AGV电量
    AGV_station_now = AGV_station  # 记录当前AGV位置
    AGV_state_now = AGV_state  # 记录当前AGV状态
    L_update = L
    LS_update = LS

    AGV_schedule = []  # 格式：[工厂、AGV编号、AGV开始移动的位置、AGV结束移动的位置，AGV开始移动的时间、AGV结束移动的时间、充电时间、工件、工序、子批、运载数量、取送件状态（取件1、送件2、返回充电站3、充电4）]
    M_schedule = []  # 格式：[工厂、机器编号、机器开始加工的时间、机器结束加工的时间、工件、工序、子批（甘特图标注）、子批]

    # 初始化工序计数器
    job_counter = {job: 0 for job in set(OS)}

    # 遍历所有工序
    for op_idx, job in enumerate(OS):
        # 更新当前工序号
        job_counter[job] += 1
        current_step = job_counter[job]
        #print(job, current_step)
        # 计算FS/MS索引（累计前面工件的总工序数 + 当前工序偏移）
        prev_jobs = [j for j in job_counter.keys() if j < job]
        # print('prev_jobs:',prev_jobs)
        total_prev_ops = sum(len([op for op in OS if op == j]) for j in prev_jobs)
        # print('total_prev_ops:',total_prev_ops)
        fs_index = total_prev_ops + (current_step - 1)
        #print('fs_index:', fs_index)

        # 获得前一道工序的分批策略
        if current_step == 1:
            prev_lot = [0]  # 首道工序使用空分批策略
        else:
            same_job_prev_op_index = sum(1 for op in OS[:op_idx] if op == job)  # 求和，求对应工件已经调度的前序工序之和
            # print('same_job_prev_op_index:',same_job_prev_op_index)
            prev_lot = L_update[total_prev_ops + same_job_prev_op_index - 1]
        # print('prev_lot:',prev_lot)

        # 获取工厂和机器和批次数量
        selected_factory = FS[fs_index]
        #print('selected_factory:',selected_factory)
        # print('job-1:',job-1)
        # print('current_step-1:',current_step-1)
        # print('selected_factory-1:',selected_factory-1)
        # print('selected_machine-1:',selected_machine-1)
        machine_options = M[job - 1][current_step - 1][selected_factory - 1]
        #print('machine_options:',machine_options)
        selected_machine = machine_options[MS[fs_index] - 1]
        # print('selected_machine-1:',selected_machine-1)
        # print('selected_machine:',selected_machine)
        selected_lot = LS_update[fs_index]
        processing_time_unit = P[job - 1][current_step - 1][selected_factory - 1][selected_machine - 1]

        # 获取上一工序的机器编号
        if current_step == 1:
            transport_start = 0
        else:
            prev_step = current_step - 1
            prev_machine = schedule[(job, prev_step)][1]
            transport_start = prev_machine

        # 设置一个参数，用来记录内循环已经调度的子批大小总和
        scheduled_lots_sum = 0
        # 以selected_lot为内循环条件，获取批次大小
        for lot in range(selected_lot):
            lot_size = L_update[fs_index][lot]  # 获取批次大小
            factory_agv_batter = AGV_batter_now[selected_factory - 1]  # 获取当前工厂的AGV电量数组
            factory_agv_station = AGV_station_now[selected_factory - 1]  # 获取当前工厂的AGV电量数组
            factory_agv_state = AGV_state_now[selected_factory - 1]
            machine_available = machine_timeline.setdefault(selected_factory, {}).get(selected_machine, 0)  # 获取机器的可用时间
            #print('machine_available:', machine_available)
            for agv_idx, batter in enumerate(factory_agv_batter):
                if batter < 12:
                    AGV_state_now[selected_factory - 1][agv_idx] = 1
                    current_pos = AGV_station[selected_factory - 1][agv_idx]  # 获取当前AGV位置
                    return_distance = D[selected_factory - 1][current_pos][0]  # 计算返程距离
                    # print('return_distance:',return_distance)
                    # 更新AGV时间轴
                    agv_id = (selected_factory, agv_idx + 1)
                    # print('agv_id:',agv_id)
                    current_time = agv_timeline.get(agv_id, 0)
                    return_end = current_time + return_distance  # 记录返程时间
                    charge_end = return_end + 3  # 记录充电时间
                    agv_timeline[agv_id] = charge_end  # 更新对应AGV时间轴
                    AGV_batter_now[selected_factory - 1][agv_idx] = 50
                    AGV_station_now[selected_factory - 1][agv_idx] = 0
                    AGV_schedule.append([selected_factory, agv_id[1], current_pos, 0,
                                         current_time, return_end, 0, job, current_step, lot + 1, 0, 3])
                    AGV_schedule.append([selected_factory, agv_id[1], current_pos, 0,
                                         return_end, charge_end, 0, job, current_step, lot + 1, 0, 4])

            if current_step == 1:
                operation_starttime = 0
                charge_events = []
                #print('selected_factory:',selected_factory)
                selected_agvs = AGV_choice(AGV_batter_now, AGV_station_now, AGV_capacity, selected_factory, D, transport_start, lot_size, agv_timeline, operation_starttime, charge_events)
                for event in charge_events:
                    AGV_schedule.append([
                        event['factory'],
                        event['agv_id'],
                        event['start_station'],  # 起始位置
                        event['end_station'],  # 充电站位置
                        event['start_time'],  # 开始返回充电站时间
                        event['move_end'],
                        0,  # 充电持续时间
                        job,
                        current_step,
                        lot + 1,
                        0,
                        3
                    ])
                    AGV_schedule.append([
                        event['factory'],
                        event['agv_id'],
                        event['start_station'],  # 起始位置
                        event['end_station'],  # 充电站位置
                        event['move_end'],  # 开始返回充电站时间
                        event['charge_end'],
                        0,  # 充电持续时间
                        job,
                        current_step,
                        lot + 1,
                        0,
                        4
                    ])
                transport_end_times = []
                for agv_info in selected_agvs:
                    agv_id, current_station, start_time, battery = agv_info  # agv_id是1-based索引
                    agv_id = agv_info[0]
                    agv_idx = agv_id - 1  # agv_idx是0-based索引
                    if current_station != transport_start:  # 如果当前AGV位置不在机器上
                        move_distance = D[selected_factory - 1][current_station][transport_start]  # 获取AGV当前位置到取件机器的距离
                        # print('move_distance:',move_distance)
                        move_batter = move_distance * 1  # 计算AGV空载消耗电量
                        agv_timeline[(selected_factory, agv_id)] = start_time + move_distance  # 更新AGV时间轴
                        AGV_batter_now[selected_factory - 1][agv_idx] = battery - move_batter  # 更新AGV电量
                        AGV_station_now[selected_factory - 1][agv_idx] = transport_start  # 更新AGV位置
                        transport_starttime = agv_timeline[(selected_factory, agv_id)]  # 计算运输开始时间
                        AGV_schedule.append([selected_factory, agv_id, current_station, transport_start,
                                             transport_starttime - move_distance, transport_starttime, 0, job,
                                             current_step, lot + 1, 0, 1])
                    else:
                        transport_starttime = start_time  # 如果当前AGV位置在机器上，直接使用AGV时间轴
                    transport_distance = D[selected_factory - 1][transport_start][selected_machine]  # 获取AGV当前位置到机器的运输距离
                    # print('transport_distance:',transport_distance)
                    transport_time = transport_distance
                    transport_end = transport_starttime + transport_time  # 计算运输结束时间
                    transport_batter = transport_distance * 2
                    agv_timeline[(selected_factory, agv_id)] = transport_end  # 更新AGV时间轴
                    AGV_batter_now[selected_factory - 1][agv_idx] -= transport_batter  # 更新AGV电量
                    AGV_station_now[selected_factory - 1][agv_idx] = selected_machine  # 更新AGV位置
                    transport_end_times.append(transport_end)  # 记录运输结束时间
                    # print('transport_end_times:',transport_end_times)
                    AGV_schedule.append(
                        [selected_factory, agv_id, transport_start, selected_machine, transport_starttime,
                         transport_end, 0, job, current_step, lot + 1, lot_size, 2])

                transport_final_time = max(transport_end_times) if transport_end_times else 0  # 取所有AGV运输结束时间的最大值
                # remaining_lot = lot_size  # 初始化剩余子批大小
                if lot_size > AGV_capacity:
                    earliest_arrival = min(transport_end_times)
                    if len(set(transport_end_times)) > 1 and earliest_arrival < machine_available:
                        available_agv = len([t for t in transport_end_times if t == earliest_arrival])
                        actual_lot = min(lot_size, available_agv * AGV_capacity)
                        M_schedule.append([selected_factory, selected_machine, earliest_arrival,
                                           earliest_arrival + processing_time_unit * actual_lot, job, current_step,
                                           f"{lot + 1}.1", lot + 1])
                        machine_timeline[selected_factory][
                            selected_machine] = earliest_arrival + processing_time_unit * actual_lot
                        remaining_lot = lot_size - actual_lot
                        #L_update[fs_index].insert(lot, actual_lot)
                        #L_update[fs_index][lot + 1] = remaining_lot
                        #LS_update[fs_index] += 1
                        machine_available = machine_timeline.setdefault(selected_factory, {}).get(selected_machine, 0)
                        process_starttime = max(transport_final_time, machine_available)
                        processing_time = processing_time_unit * remaining_lot  # 计算加工时间
                        # print(processing_time)
                        process_endtime = process_starttime + processing_time  # 计算加工结束时间
                        machine_timeline[selected_factory][selected_machine] = process_endtime  # 更新机器时间轴
                        M_schedule.append(
                            [selected_factory, selected_machine, process_starttime, process_endtime, job, current_step,
                             f"{lot + 1}.2", lot + 2])
                    else:
                        process_starttime = max(transport_final_time, machine_available)
                        processing_time = processing_time_unit * lot_size  # 计算加工时间
                        # print(processing_time)
                        process_endtime = process_starttime + processing_time  # 计算加工结束时间
                        machine_timeline[selected_factory][selected_machine] = process_endtime  # 更新机器时间轴
                        M_schedule.append(
                            [selected_factory, selected_machine, process_starttime, process_endtime, job, current_step,
                             lot + 1, lot + 1])
                else:
                    process_starttime = max(transport_final_time, machine_available)
                    processing_time = processing_time_unit * lot_size  # 计算加工时间
                    # print(processing_time)
                    process_endtime = process_starttime + processing_time  # 计算加工结束时间
                    machine_timeline[selected_factory][selected_machine] = process_endtime  # 更新机器时间轴
                    M_schedule.append(
                        [selected_factory, selected_machine, process_starttime, process_endtime, job, current_step,
                         lot + 1, lot + 1])

            else:
                scheduled_lots_sum += lot_size  # 更新已经调度的工件数量
                total_size = scheduled_lots_sum  # 用来记录用来比较的工件总数
                # print('total_size:',total_size)
                accumulated = 0  # 用来记录前一工序勇于比较的子批大小和
                prev_sub_batch = 0  # 用来记录比较的上一工序的子批编号
                for i, batch in enumerate(prev_lot):
                    accumulated += batch
                    prev_sub_batch = i + 1
                    if accumulated >= total_size:
                        break
                # print('accumulated:',accumulated)
                # print('prev_sub_batch:', prev_sub_batch)
                prev_step = current_step - 1  # 上一工序
                prev_factory = schedule[(job, prev_step)][0]  # 上一工序的工厂
                prev_machine = schedule[(job, prev_step)][1]  # 前序工序所在机器
                # print('prev_machine:',prev_machine)
                prev_process_end = 0  # 初始化前序工序对应子批的加工完成时间
                prev_process_end = []
                for entry in reversed(M_schedule):
                    if (entry[0] == prev_factory and
                            entry[1] == prev_machine and
                            entry[4] == job and
                            entry[5] == prev_step):
                        prev_process_end.append(entry[3])
                        # print('prev_factory:',prev_factory)
                        # print('prev_machine:', prev_machine)
                        # print('prev_step:', prev_step)
                        # print('prev_sub_batch:', prev_sub_batch)
                        # print('prev_process_end:', prev_process_end)
                        # break
                lots_starttime = prev_process_end[-prev_sub_batch]
                # print('prev_process_end:', prev_process_end)
                # print('lots_starttime:', lots_starttime)
                charge_events = []
                selected_agvs = AGV_choice(AGV_batter_now, AGV_station_now, AGV_capacity, selected_factory, D, transport_start,
                                           lot_size, agv_timeline, lots_starttime, charge_events)
                # print('charge_events:',charge_events)
                for event in charge_events:
                    AGV_schedule.append([
                        event['factory'],
                        event['agv_id'],
                        event['start_station'],  # 起始位置
                        event['end_station'],  # 充电站位置
                        event['start_time'],  # 开始返回充电站时间
                        event['move_end'],
                        0,  # 充电持续时间
                        job,
                        current_step,
                        lot + 1,
                        0,
                        3
                    ])
                    AGV_schedule.append([
                        event['factory'],
                        event['agv_id'],
                        event['start_station'],  # 起始位置
                        event['end_station'],  # 充电站位置
                        event['move_end'],  # 开始返回充电站时间
                        event['charge_end'],
                        0,  # 充电持续时间
                        job,
                        current_step,
                        lot + 1,
                        0,
                        4
                    ])
                transport_end_times = []
                for agv_info in selected_agvs:
                    agv_id, current_station, start_time, battery = agv_info  # agv_id是1-based索引
                    # print('start_time:', start_time)
                    agv_id = agv_info[0]
                    agv_idx = agv_id - 1  # agv_idx是0-based索引
                    if transport_start != selected_machine:
                        if current_station != transport_start:  # 如果当前AGV位置不在机器上
                            move_distance = D[selected_factory - 1][current_station][
                                transport_start]  # 获取AGV当前位置到取件机器的距离
                            # print('move_distance:',move_distance)
                            move_batter = move_distance * 1  # 计算AGV空载消耗电量
                            agv_timeline[(selected_factory, agv_id)] = start_time + move_distance  # 更新AGV时间轴
                            AGV_batter_now[selected_factory - 1][agv_idx] = battery - move_batter  # 更新AGV电量
                            AGV_station_now[selected_factory - 1][agv_idx] = transport_start  # 更新AGV位置
                            transport_starttime = agv_timeline[(selected_factory, agv_id)]  # 计算运输开始时间
                            AGV_schedule.append([selected_factory, agv_id, current_station, transport_start,
                                                 transport_starttime - move_distance, transport_starttime, 0, job,
                                                 current_step, lot + 1, 0, 1])
                        else:
                            transport_starttime = start_time  # 如果当前AGV位置在机器上，直接使用AGV时间轴
                        transport_distance = D[selected_factory - 1][transport_start][
                            selected_machine]  # 获取AGV当前位置到机器的运输距离
                        # print('transport_distance:',transport_distance)
                        transport_time = transport_distance
                        transport_end = transport_starttime + transport_time  # 计算运输结束时间
                        transport_batter = transport_distance * 2
                        agv_timeline[(selected_factory, agv_id)] = transport_end  # 更新AGV时间轴
                        AGV_batter_now[selected_factory - 1][agv_idx] -= transport_batter  # 更新AGV电量
                        AGV_station_now[selected_factory - 1][agv_idx] = selected_machine  # 更新AGV位置
                        transport_end_times.append(transport_end)  # 记录运输结束时间
                        # print('transport_end_times:',transport_end_times)
                        AGV_schedule.append(
                            [selected_factory, agv_id, transport_start, selected_machine, transport_starttime,
                             transport_end, 0, job, current_step, lot + 1, lot_size, 2])
                    else:
                        transport_distance = 0  # 获取AGV当前位置到机器的运输距离
                        # print('transport_distance:',transport_distance)
                        transport_time = transport_distance
                        transport_end = start_time + transport_time  # 计算运输结束时间
                        transport_batter = transport_distance * 2
                        agv_timeline[(selected_factory, agv_id)] = transport_end  # 更新AGV时间轴
                        AGV_batter_now[selected_factory - 1][agv_idx] -= transport_batter  # 更新AGV电量
                        AGV_station_now[selected_factory - 1][agv_idx] = selected_machine  # 更新AGV位置
                        transport_end_times.append(transport_end)  # 记录运输结束时间

                transport_final_time = max(transport_end_times) if transport_end_times else 0  # 取所有AGV运输结束时间的最大值
                # remaining_lot = lot_size  # 初始化剩余子批大小
                if lot_size > AGV_capacity:
                    earliest_arrival = min(transport_end_times)
                    # print('earliest_arrival:', earliest_arrival)
                    if len(set(transport_end_times)) > 1 and earliest_arrival < machine_available:
                        available_agv = len([t for t in transport_end_times if t == earliest_arrival])
                        actual_lot = min(lot_size, available_agv * AGV_capacity)
                        process_starttime = max(earliest_arrival, machine_available)
                        M_schedule.append([selected_factory, selected_machine, process_starttime,
                                           process_starttime + processing_time_unit * actual_lot, job, current_step,
                                           f"{lot + 1}.1", lot + 1])
                        machine_timeline[selected_factory][
                            selected_machine] = process_starttime + processing_time_unit * actual_lot
                        remaining_lot = lot_size - actual_lot
                        #L_update[fs_index].insert(lot, actual_lot)
                        #L_update[fs_index][lot + 1] = remaining_lot
                        #LS_update[fs_index] += 1
                        machine_available = machine_timeline.setdefault(selected_factory, {}).get(selected_machine, 0)
                        process_starttime = max(transport_final_time, machine_available)
                        processing_time = processing_time_unit * remaining_lot  # 计算加工时间
                        # print(processing_time)
                        process_endtime = process_starttime + processing_time  # 计算加工结束时间
                        machine_timeline[selected_factory][selected_machine] = process_endtime  # 更新机器时间轴
                        M_schedule.append(
                            [selected_factory, selected_machine, process_starttime, process_endtime, job, current_step,
                             f"{lot + 1}.2", lot + 2])
                    else:
                        process_starttime = max(transport_final_time, machine_available)
                        processing_time = processing_time_unit * lot_size  # 计算加工时间
                        # print(processing_time)
                        process_endtime = process_starttime + processing_time  # 计算加工结束时间
                        machine_timeline[selected_factory][selected_machine] = process_endtime  # 更新机器时间轴
                        M_schedule.append(
                            [selected_factory, selected_machine, process_starttime, process_endtime, job, current_step,
                             lot + 1, lot + 1])
                else:
                    process_starttime = max(transport_final_time, machine_available)
                    processing_time = processing_time_unit * lot_size  # 计算加工时间
                    # print(processing_time)
                    process_endtime = process_starttime + processing_time  # 计算加工结束时间
                    machine_timeline[selected_factory][selected_machine] = process_endtime  # 更新机器时间轴
                    M_schedule.append(
                        [selected_factory, selected_machine, process_starttime, process_endtime, job, current_step,
                         lot + 1, lot + 1])

        # 存储调度结果
        schedule[(job, current_step)] = (selected_factory, selected_machine)
    #print("AGV_schedule:", AGV_schedule)
    #print("M_schedule:", M_schedule)
    return AGV_schedule, M_schedule


def plot_gantt(AGV_schedule, M_schedule):
    """绘制调度甘特图"""
    plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']  # 微软雅黑

    # 创建颜色映射
    jobs = sorted({m[4] for m in M_schedule})
    colors = plt.cm.tab10(np.linspace(0, 1, len(jobs)))
    job_color = {job: color for job, color in zip(jobs, colors)}

    # 按工厂分组生成纵轴标签
    factories = sorted({agv[0] for agv in AGV_schedule} | {m[0] for m in M_schedule})
    y_ticks = []

    # 为每个工厂生成AGV和机器标签
    for factory in sorted(factories, reverse=True):
        # AGV标签（工厂内AGV按编号排序）
        factory_agvs = sorted(
            {f"F{factory}_AGV{agv[1]}" for agv in AGV_schedule if agv[0] == factory},
            key=lambda x: int(x.split('_')[1][3:]), reverse=True
        )
        # 机器标签（工厂内机器按编号排序）
        factory_machines = sorted(
            {f"F{factory}_M{m[1]}" for m in M_schedule if m[0] == factory},
            key=lambda x: int(x.split('_')[1][1:]), reverse=True
        )
        y_ticks.extend(factory_machines + factory_agvs)

    # 初始化绘图
    fig, ax = plt.subplots(figsize=(15, len(y_ticks) * 0.5 + 2))

    # 绘制AGV调度
    for agv in AGV_schedule:
        y_label = f"F{agv[0]}_AGV{agv[1]}"
        y_pos = y_ticks.index(y_label)
        start, end = agv[4], agv[5]

        # 设置样式
        if agv[11] == 4:  # 充电
            color = 'lightgreen'
            hatch = ''
        elif agv[11] == 3:  # 返回充电
            color = 'white'
            hatch = ''
        else:
            color = job_color[agv[7]]
            hatch = '//' if agv[11] == 1 else '\\\\'

        ax.barh(y_pos, left=start, width=end - start, height=0.3,
                color=color, edgecolor='black',
                hatch=hatch, alpha=0.8)

        # 添加标注
        if agv[11] not in (3, 4):
            # label = f"{agv[8]}_{agv[9]}\n{agv[10]}" if agv[10] != 0 else f"{agv[8]}_{agv[9]}"
            label = f"({agv[7]},{agv[8]})_{agv[9]}"
            ax.text((start + end) / 2, y_pos, label,
                    ha='center', va='center', fontsize=8)
        elif agv[11] == 3:  # 返回充电
            label = f"Return"
            ax.text((start + end) / 2, y_pos, label,
                    ha='center', va='center', fontsize=8)

    # 绘制机器调度
    for m in M_schedule:
        y_label = f"F{m[0]}_M{m[1]}"
        y_pos = y_ticks.index(y_label)
        start, end = m[2], m[3]
        sublot = m[6]
        # sublot = m[6].split('.')[1] if '.' in str(m[6]) else ''

        ax.barh(y_pos, left=start, width=end - start,
                color=job_color[m[4]], edgecolor='black')

        # 添加标注
        label = f"O({m[4]},{m[5]})_{sublot}"
        # label = f"O({m[4]},{m[5]})_{sublot}" if sublot else f"O({m[4]},{m[5]})"
        ax.text((start + end) / 2, y_pos, label,
                ha='center', va='center', fontsize=8, color='white')

    # 设置坐标轴
    ax.set_yticks(range(len(y_ticks)))
    ax.set_yticklabels(y_ticks)
    ax.invert_yaxis()
    ax.set_xlabel('时间')
    ax.set_title('生产调度甘特图')

    # 创建图例（保持原有逻辑）
    # ... existing legend code ...

    plt.tight_layout()
    plt.show()

#schedule = decode(OS, FS, MS, LS, L, P, AGV_batter, AGV_station, AGV_state, D, M)
#agv_schedule = schedule[0]  # 提取AGV调度记录
#m_schedule = schedule[1]  # 提取机器调度记录

 #绘制甘特图
#plot_gantt(agv_schedule, m_schedule)