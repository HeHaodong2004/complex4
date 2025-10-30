# parameter.py

# saving path
FOLDER_NAME = 'pred7'
model_path = f'checkpoints/{FOLDER_NAME}'
train_path = f'{model_path}/train'
gifs_path = f'{model_path}/gifs'

# predictor settings
generator_path = f'checkpoints/wgan_3000'
N_GEN_SAMPLE = 4
N_AGENTS = 4

# save training data
SUMMARY_WINDOW = 32
LOAD_MODEL = False
SAVE_IMG_GAP = 500

# map / planning resolution
CELL_SIZE = 0.4
NODE_RESOLUTION = 2
FRONTIER_CELL_SIZE = 2 * CELL_SIZE

# map representation
FREE = 255
OCCUPIED = 1
UNKNOWN = 127

# sensor / utility
SENSOR_RANGE = 16
UTILITY_RANGE = 0.8 * SENSOR_RANGE
MIN_UTILITY = 1

# updating map range
UPDATING_MAP_SIZE = 4 * SENSOR_RANGE + 4 * NODE_RESOLUTION

# training
MAX_EPISODE_STEP = 328
REPLAY_SIZE = 10000
MINIMUM_BUFFER_SIZE = 2000
BATCH_SIZE = 64
LR = 1e-5
GAMMA = 1
NUM_META_AGENT = 18

# network
NODE_INPUT_DIM = 9
EMBEDDING_DIM = 128

# graph
K_SIZE = 25
NODE_PADDING_SIZE = 6300

# GPU
USE_GPU = True
USE_GPU_GLOBAL = True
NUM_GPU = 3

USE_WANDB = False

# comms / motion cost
COMMS_RANGE = 32.0
MAX_TRAVEL_COEF = 0
TOTAL_TRAVEL_COEF = 0

INTENT_HORIZON = 3

# ================= Rendezvous (显式合同，双点) =================
RDV_VERBOSE = True

# 候选池：仅在“全连通 & 无合同”时，降频更新
RDV_CAND_UPDATE_EVERY = 6     # steps
RDV_CAND_K = 400              # 候选采样上限
RDV_TOP_M = 40
RDV_CAND_STRIDE = 3           # 网格稀疏
RDV_TAU_FREE = 0.60           # 预测自由概率阈值（可通行）

# 候选评分（信息/同步/风险）
RDV_INFO_RADIUS_M = 8.0
RDV_ALPHA = 1.0
RDV_BETA  = 0.5
RDV_GAMMA = 0.2

# 估计的时间窗（只用于协商展示；真正执行时会重算调度）
RDV_WINDOW_ALPHA_EARLY = 0.30
RDV_WINDOW_BETA_EARLY  = 6.0
RDV_WINDOW_ALPHA_LATE  = 0.40
RDV_WINDOW_BETA_LATE   = 8.0

# 见面区域半径（相对通信范围）
RDV_REGION_FRAC = 0.45   # r = frac * COMMS_RANGE

# 双点：备选与主点的最小间距
RDV_BACKUP_MIN_DIST = 10.0   # meters

# 机会约束调度（断联触发时重算）
RDV_TT_N_SAMPLES = 16
RDV_EPSILON = 0.15   # 至少 (1-eps) 置信达成

# D* Lite 控制（仅出发后）
RDV_PLAN_REPLAN_EVERY = 2
RDV_COSTMAP_UPDATE_EVERY = 4
RDV_DSTAR_MAX_EXPAND = 20000

# 代价图
RDV_RISK_LAMBDA = 0.6    # 风险系数 (1 - p_free)
RDV_INFO_EPS    = 0.05   # 已知 free 的微小惩罚，鼓励沿途探索但不破坏正成本
RDV_ALLOW_UNKNOWN_IN_DSTAR = False