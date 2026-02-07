<template>
  <div class="sub-strategy-container">
    <el-card header="附属策略管理" class="strategy-card">
      <!-- 策略总览 -->
      <el-row :gutter="20" class="strategy-overview">
        <el-col :span="8">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #1890ff; font-weight: bold;">策略总览</span>
            </template>
            <div class="overview-content">
              <div class="stat-item">
                <span class="stat-label">运行中策略</span>
                <span class="stat-value">{{ runningStrategiesCount }}</span>
              </div>
              <div class="stat-item">
                <span class="stat-label">总资产规模</span>
                <span class="stat-value">{{ totalStrategyAssets.toLocaleString() }}元</span>
              </div>
              <div class="stat-item">
                <span class="stat-label">占主组合比例</span>
                <span class="stat-value">{{ strategyAssetRatio }}%</span>
              </div>
              <div class="stat-item">
                <span class="stat-label">本月收益</span>
                <span class="stat-value" :class="{ 'positive': monthlyReturn > 0, 'negative': monthlyReturn < 0 }">
                  {{ monthlyReturn > 0 ? '+' : '' }}{{ monthlyReturn }}%
                </span>
              </div>
            </div>
          </el-card>
        </el-col>
        
        <el-col :span="16">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #1890ff; font-weight: bold;">策略运行状态</span>
            </template>
            <el-table :data="strategyStatus" style="width: 100%">
              <el-table-column prop="name" label="策略名称" width="150" />
              <el-table-column prop="target" label="标的ETF" width="100" />
              <el-table-column prop="status" label="状态" width="100">
                <template #default="{ row }">
                  <el-tag :type="getStatusTagType(row.status)" size="small">
                    {{ row.status }}
                  </el-tag>
                </template>
              </el-table-column>
              <el-table-column prop="assets" label="资产规模" />
              <el-table-column prop="return" label="累计收益" />
              <el-table-column label="操作" width="120">
                <template #default="{ row }">
                  <el-button size="small" @click="viewStrategyDetail(row)">详情</el-button>
                </template>
              </el-table-column>
            </el-table>
          </el-card>
        </el-col>
      </el-row>

      <!-- 季度网格策略详情 -->
      <el-card header="季度网格策略详情" class="grid-strategy" style="margin-top: 20px;">
        <el-alert
          v-if="gridStrategy.terminationTriggered"
          title="⚠️ 主系统信号触发，网格策略已终止"
          type="warning"
          description="检测到主系统发出L2或更高级别信号，所有附属策略必须立即终止并将资产合并回主组合"
          show-icon
          :closable="false"
        />
        
        <el-row :gutter="20">
          <el-col :span="12">
            <el-card shadow="hover">
              <template #header>
                <span style="color: #52c41a; font-weight: bold;">策略参数</span>
              </template>
              <div class="strategy-params">
                <p><strong>标的ETF：</strong>{{ gridStrategy.targetETF }}</p>
                <p><strong>网格区间：</strong>{{ gridStrategy.gridRange.join(' - ') }}元</p>
                <p><strong>网格数量：</strong>{{ gridStrategy.gridCount }}格</p>
                <p><strong>每格金额：</strong>{{ gridStrategy.gridAmount }}元</p>
                <p><strong>运行周期：</strong>{{ gridStrategy.period }}季度</p>
                <p><strong>最大规模：</strong>≤主组合{{ gridStrategy.maxRatio }}%</p>
              </div>
            </el-card>
          </el-col>
          
          <el-col :span="12">
            <el-card shadow="hover">
              <template #header>
                <span style="color: #52c41a; font-weight: bold;">当前状态</span>
              </template>
              <div class="current-status">
                <p><strong>当前价格：</strong>{{ gridStrategy.currentPrice }}元</p>
                <p><strong>持仓数量：</strong>{{ gridStrategy.position }}股</p>
                <p><strong>持仓成本：</strong>{{ gridStrategy.avgCost }}元</p>
                <p><strong>浮动盈亏：</strong>
                  <span :class="{ 'positive': gridStrategy.floatingPnl > 0, 'negative': gridStrategy.floatingPnl < 0 }">
                    {{ gridStrategy.floatingPnl > 0 ? '+' : '' }}{{ gridStrategy.floatingPnl }}%
                  </span>
                </p>
                <p><strong>下一操作：</strong>{{ gridStrategy.nextAction }}</p>
                <p><strong>触发条件：</strong>{{ gridStrategy.triggerCondition }}</p>
              </div>
            </el-card>
          </el-col>
        </el-row>
        
        <div class="strategy-actions" style="margin-top: 20px; text-align: center;">
          <el-button 
            v-if="!gridStrategy.terminationTriggered" 
            type="danger" 
            size="large" 
            @click="terminateGridStrategy"
          >
            <el-icon><Close /></el-icon>
            终止策略
          </el-button>
          <el-button 
            v-else 
            type="primary" 
            size="large" 
            @click="mergeAssetsToMain"
          >
            <el-icon><Refresh /></el-icon>
            合并资产至主组合
          </el-button>
          <el-button type="warning" size="large" @click="viewStrategyReport">
            <el-icon><Document /></el-icon>
            查看策略报告
          </el-button>
        </div>
      </el-card>

      <!-- 策略终止条件监控 -->
      <el-card header="策略终止条件监控" class="termination-monitor" style="margin-top: 20px;">
        <el-table :data="terminationConditions" style="width: 100%">
          <el-table-column prop="condition" label="终止条件" width="200" />
          <el-table-column prop="description" label="说明" />
          <el-table-column prop="currentStatus" label="当前状态" width="100">
            <template #default="{ row }">
              <el-tag :type="row.currentStatus ? 'danger' : 'success'" size="small">
                {{ row.currentStatus ? '已触发' : '未触发' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作" width="120">
            <template #default="{ row }">
              <el-button 
                v-if="row.currentStatus" 
                size="small" 
                type="danger" 
                @click="handleTermination(row)"
              >
                立即终止
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-card>

      <!-- 新策略配置 -->
      <el-card header="新策略配置" class="new-strategy" style="margin-top: 20px;">
        <el-form :model="newStrategy" label-width="120px">
          <el-form-item label="策略类型">
            <el-select v-model="newStrategy.type" placeholder="选择策略类型">
              <el-option label="季度网格策略" value="grid" />
              <el-option label="均值回归策略" value="meanReversion" />
              <el-option label="动量策略" value="momentum" />
            </el-select>
          </el-form-item>
          <el-form-item label="标的ETF">
            <el-select v-model="newStrategy.targetETF" placeholder="选择标的ETF">
              <el-option label="510330.XSHG - 沪深300ETF" value="510330.XSHG" />
              <el-option label="159915.XSHE - 创业板ETF" value="159915.XSHE" />
              <el-option label="510500.XSHG - 中证500ETF" value="510500.XSHG" />
              <el-option label="513100.XSHG - 纳指ETF" value="513100.XSHG" />
              <el-option label="159920.XSHE - 恒生ETF" value="159920.XSHE" />
            </el-select>
          </el-form-item>
          <el-form-item label="最大规模限制">
            <el-input-number 
              v-model="newStrategy.maxRatio" 
              :min="1" 
              :max="5" 
              :step="0.5"
            />
            <span style="margin-left: 10px;">% (不得超过主组合5%)</span>
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="createNewStrategy">创建新策略</el-button>
          </el-form-item>
        </el-form>
      </el-card>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

// 策略总览数据
const runningStrategiesCount = ref(1)
const totalStrategyAssets = ref(12500)
const monthlyReturn = ref(2.5)

// 策略状态
const strategyStatus = ref([
  {
    name: '季度网格策略',
    target: '159915.XSHE',
    status: '运行中',
    assets: '12,500元',
    return: '+2.5%'
  }
])

// 季度网格策略详情
const gridStrategy = ref({
  targetETF: '159915.XSHE',
  gridRange: [1.8, 2.5],
  gridCount: 8,
  gridAmount: 1500,
  period: '当前',
  maxRatio: 4.2,
  currentPrice: 2.12,
  position: 5800,
  avgCost: 2.15,
  floatingPnl: -1.4,
  nextAction: '等待价格跌至2.05元买入',
  triggerCondition: '价格触及网格线',
  terminationTriggered: false
})

// 终止条件监控
const terminationConditions = ref([
  {
    condition: '主系统L2或更高级别信号',
    description: '主系统发出再平衡或风控信号，所有附属策略必须立即终止',
    currentStatus: false
  },
  {
    condition: '策略规模超过5%限制',
    description: '附属策略总规模不得超过主组合总资产的5%',
    currentStatus: false
  },
  {
    condition: '季度重置',
    description: '每个季度结束时，网格策略自动重置',
    currentStatus: false
  },
  {
    condition: '破网风险',
    description: '价格突破网格区间，策略失效',
    currentStatus: false
  }
])

// 新策略配置
const newStrategy = ref({
  type: '',
  targetETF: '',
  maxRatio: 3
})

// 计算属性
const strategyAssetRatio = computed(() => {
  return ((totalStrategyAssets.value / 300000) * 100).toFixed(1)
})

// 方法
const getStatusTagType = (status: string) => {
  const typeMap: Record<string, string> = {
    '运行中': 'success',
    '已终止': 'info',
    '暂停中': 'warning',
    '异常': 'danger'
  }
  return typeMap[status] || 'info'
}

const viewStrategyDetail = (row: any) => {
  ElMessageBox.alert(
    `策略详情：\n` +
    `名称：${row.name}\n` +
    `标的：${row.target}\n` +
    `状态：${row.status}\n` +
    `资产：${row.assets}\n` +
    `收益：${row.return}`,
    '策略详情'
  )
}

const terminateGridStrategy = async () => {
  try {
    await ElMessageBox.confirm(
      '确认终止季度网格策略？终止后策略将不再运行，资产将保留在当前状态。',
      '确认终止',
      {
        confirmButtonText: '确认终止',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    
    gridStrategy.value.terminationTriggered = true
    strategyStatus.value[0].status = '已终止'
    ElMessage.success('网格策略已终止')
    
  } catch (error) {
    ElMessage.info('操作已取消')
  }
}

const mergeAssetsToMain = async () => {
  try {
    await ElMessageBox.confirm(
      '确认将网格策略资产合并回主组合？此操作将触发主组合的权重重新计算。',
      '确认合并',
      {
        confirmButtonText: '确认合并',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    
    // 模拟合并过程
    ElMessage.success('资产合并中...')
    setTimeout(() => {
      runningStrategiesCount.value = 0
      totalStrategyAssets.value = 0
      ElMessage.success('资产合并完成，主组合权重已重新计算')
    }, 2000)
    
  } catch (error) {
    ElMessage.info('操作已取消')
  }
}

const viewStrategyReport = () => {
  ElMessage.info('打开策略报告页面')
}

const handleTermination = (row: any) => {
  ElMessageBox.alert(
    `终止条件已触发：${row.condition}\n\n` +
    '系统将自动终止相关策略并合并资产回主组合。',
    '终止条件触发'
  )
}

const createNewStrategy = () => {
  if (!newStrategy.value.type || !newStrategy.value.targetETF) {
    ElMessage.warning('请选择策略类型和标的ETF')
    return
  }
  
  const typeMap: Record<string, string> = {
    'grid': '季度网格策略',
    'meanReversion': '均值回归策略',
    'momentum': '动量策略'
  }
  
  strategyStatus.value.push({
    name: typeMap[newStrategy.value.type],
    target: newStrategy.value.targetETF,
    status: '运行中',
    assets: '0元',
    return: '0%'
  })
  
  runningStrategiesCount.value += 1
  ElMessage.success('新策略创建成功')
  newStrategy.value = { type: '', targetETF: '', maxRatio: 3 }
}

onMounted(() => {
  console.log('附属策略管理页面已加载')
})
</script>

<style scoped>
.sub-strategy-container {
  padding: 20px;
}

.strategy-card {
  min-height: 600px;
}

.overview-content {
  text-align: center;
}

.stat-item {
  display: flex;
  justify-content: space-between;
  margin: 10px 0;
  padding: 8px 0;
  border-bottom: 1px solid #f0f0f0;
}

.stat-label {
  color: #666;
}

.stat-value {
  font-weight: bold;
  color: #333;
}

.stat-value.positive {
  color: #f56c6c;
}

.stat-value.negative {
  color: #67c23a;
}

.strategy-params p,
.current-status p {
  margin: 8px 0;
  color: #333;
}

.strategy-actions {
  text-align: center;
}

.strategy-actions .el-button {
  margin: 0 10px;
}
</style>