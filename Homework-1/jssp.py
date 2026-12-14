import random
import matplotlib.pyplot as plt
import numpy as np

random.seed(42)

N_JOBS = 10
N_MACHINES = 10
OPS_PER_JOB = 10
POPULATION_SIZE = 100


# 1. 入力データの生成
jobs = []

for i in range(N_JOBS):
    operations = []

    for j in range(OPS_PER_JOB):
        machine = random.randint(0, N_MACHINES - 1)
        duration = random.randint(1, 10)

        operations.append((machine, duration))

    jobs.append(operations)

print(jobs)


# 2. 個体の生成
def create_individual():
    individual = []

    for i in range(N_JOBS):
        for j in range(OPS_PER_JOB):
            individual.append(i)

    random.shuffle(individual)

    return individual


# 3. Makespan（全作業の完了時間）の計算
def evaluate(individual):
    job_next = [0] * N_JOBS
    job_avail = [0] * N_JOBS
    machine_avail = [0] * N_MACHINES

    for j in individual:
        op_idx = job_next[j]
        machine, duration = jobs[j][op_idx]

        start = max(machine_avail[machine], job_avail[j])
        end = start + duration

        job_avail[j] = end
        machine_avail[machine] = end
        job_next[j] += 1

    return max(job_avail)


# 4. Population（個体群）の生成
population = []

for i in range(POPULATION_SIZE):
    population.append(create_individual())


# 5. Selection（選択）
def selection(population):
    candidates = random.sample(population, 3)

    parent = min(candidates, key=evaluate)

    return parent


# 6. Crossover（交叉）
def crossover(parent1, parent2):
    child = [-1] * len(parent1)

    selected_job = random.randint(0, N_JOBS - 1)

    # 親1から特定のJobを継承
    for i in range(len(parent1)):
        if parent1[i] == selected_job:
            child[i] = parent1[i]

    # 親2から残りのJobを取得
    remaining = []

    for job in parent2:
        if job != selected_job:
            remaining.append(job)

    # 子の空欄を埋める
    idx = 0

    for i in range(len(child)):
        if child[i] == -1:
            child[i] = remaining[idx]
            idx += 1

    return child


def mutation(individual):
    child = individual.copy()

    i, j = random.sample(range(len(child)), 2)

    child[i], child[j] = child[j], child[i]

    return child


GENERATIONS = 200
MUTATION_RATE = 0.1

best = min(population, key=evaluate).copy()
print("Initial makespan:", evaluate(best))

for generation in range(GENERATIONS):
    new_population = []

    while len(new_population) < POPULATION_SIZE:

        # 親を2個体選択
        parent1 = selection(population)
        parent2 = selection(population)

        # 交叉
        child = crossover(parent1, parent2)

        # 10%の確率で突然変異
        if random.random() < MUTATION_RATE:
            child = mutation(child)

        # 次世代に追加
        new_population.append(child)


    population = new_population

    # 現在の世代で最も優秀な個体を取得
    current_best = min(population, key=evaluate)

    # 過去の最良個体より優秀なら更新
    if evaluate(current_best) < evaluate(best):
        best = current_best.copy()

print("Best makespan:", evaluate(best))



# 7. スケジュールの生成
job_next = [0] * N_JOBS
job_avail = [0] * N_JOBS
machine_avail = [0] * N_MACHINES

plt.figure(figsize=(14, 6))
colors = plt.get_cmap("tab10")

for j in best:
    op_idx = job_next[j]
    machine, duration = jobs[j][op_idx]

    start = max(machine_avail[machine], job_avail[j])
    end = start + duration

    job_avail[j] = end
    machine_avail[machine] = end
    job_next[j] += 1

    # ガントチャートの描画
    plt.barh(machine, duration, left=start,
             color=colors(j), edgecolor="black")

    plt.text(start + duration / 2, machine, f"J{j}",
             ha="center", va="center", fontsize=8)

plt.xlabel("Time")
plt.ylabel("Machine")
plt.yticks(range(N_MACHINES))
plt.title(f"Genetic Algorithm Result (Makespan: {evaluate(best)})")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

plt.savefig("jssp_result.png", dpi=300)
plt.show()