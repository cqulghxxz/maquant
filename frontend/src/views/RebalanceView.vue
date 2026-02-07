<template>
  <div class="rebalance">
    <!-- 再平衡类型选择 -->
    <el-card header="再平衡操作">
      <!-- 当期投入资金设置 - A1 4.5节 -->
      <div class="investment-setting">
        <el-form :inline="true" label-width="120px">
          <el-form-item label="当期投入资金">
            <el-input-number
              v-model="currentInvestment"
              :min="0"
              :max="20000"
              :step="100"
              controls-position="right"
              style="width: 200px;"
            />
            <span style="margin-left: 10px;">元</span>
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="setDefaultInvestment">设为默认值</el-button>
          </el-form-item>
        </el-form>
        
        <el-alert
          :title="`当前资金设置：${formatCurrency(currentInvestment)}（${getInvestmentDescription()}）`"
          :type="getInvestmentAlertType()"
          show-icon
          :closable="false"
          style="margin-top: 10px;"
        />
      </div>
      
      <el-row :gutter="20" style="margin-top: 20px;">
        <el-col :span="8">
          <el-card shadow="hover" class="rebalance-card" @click="executeRebalance('threshold')">
            <div class="card-content">
              <el-icon size="48" color="#ff4d4f"><Warning /></el-icon>
              <h3>阈值再平衡</h3>
              <p>当资产权重突破容忍区间时执行</p>
              <p><strong>资金设置：</strong>当期投入资金 = 0元</p>
              <el-tag v-if="hasThresholdBreach" type="danger">需要执行</el-tag>
              <el-tag v-else type="success">正常</el-tag>
            </div>
          </el-card>
        </el-col>
        
        <el-col :span="8">
          <el-card shadow="hover" class="rebalance-card" @click="executeRebalance('quarterly')">
            <div class="card-content">
              <el-icon size="48" color="#1890ff"><Calendar /></el-icon>
              <h3>季度定投再平衡</h3>
              <p>4月1日、7月1日、10月1日执行</p>
              <p><strong>资金设置：</strong>当期投入资金 = 7,500元</p>
              <el-tag v-if="isQuarterlyRebalanceDay" type="warning">今日执行</el-tag>
              <el-tag v-else type="info">等待执行</el-tag>
            </div>
          </el-card>
        </el-col>
        
        <el-col :span="8">
          <el-card shadow="hover" class="rebalance-card" @click="executeRebalance('annual')">
            <div class="card-content">
              <el-icon size="48" color="#52c41a"><Star /></el-icon>
              <h3>年度再平衡</h3>
              <p>12月30日执行，合并第一季度定投</p>
              <p><strong>资金设置：</strong>当期投入资金 = 7,500元</p>
              <el-tag v-if="isAnnualRebalanceDay" type="warning">今日执行</el-tag>
              <el-tag v-else type="info">等待执行</el-tag>
            </div>
          </el-card>
        </el-col>
      </el-row>
    </el-card>

    <!-- 倾斜配置模式可视化 - A1 4.3节 -->
    <el-card v-if="showTiltConfiguration" header="倾斜配置模式" class="tilt-configuration">
      <el-alert
        title="进入倾斜配置模式"
        description="无资产突破容忍区间，优先使用新资金将组合推向目标配置"
        type="info"
        show-icon
        :closable="false"
      />
      
      <div class="tilt-simulation">
        <h4>动态模拟分配循环</h4>
        <el-table :data="tiltSimulationSteps" stripe>
          <el-table-column prop="step" label="步骤" width="80" />
          <el-table-column prop="etfName" label="分配标的" />
          <el-table-column prop="amount" label="分配金额" align="right">
            <template #default="{ row }">
              {{ formatCurrency(row.amount) }}
            </template>
          </el-table-column>
          <el-table-column prop="remaining" label="剩余资金" align="right">
            <template #default="{ row }">
              {{ formatCurrency(row.remaining) }}
            </template>
          </el-table-column>
          <el-table-column prop="deviation" label="负偏离" align="center">
            <template #default="{ row }">
              <span style="color: #ff4d4f;">{{ (row.deviation * 100).toFixed(1) }}%</span>
            </template>
          </el-table-column>
        </el-table>
        
        <div class="tilt-result" style="margin-top: 20px;">
          <el-alert
            :title="`最终负偏离冠军：${finalNegativeDeviationChampion.etfName}（负偏离${(finalNegativeDeviationChampion.deviation * 100).toFixed(1)}%）`"
            description="该ETF被确定为接下来一个季度网格策略的运行标的"
            type="success"
            show-icon
          />
        </div>
      </div>
    </el-card>

    <!-- 再平衡核心算法界面 - A1 4.5节 -->
    <el-card v-if="showRebalanceAlgorithm" header="再平衡核心算法" class="rebalance-algorithm">
      <el-row :gutter="20">
        <el-col :span="8">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #1890ff; font-weight: bold;">算法步骤</span>
            </template>
            <div class="algorithm-steps">
              <div class="step">
                <strong>1. 新总资产计算</strong>
                <p>新总资产 = 当前总资产 + 当期投入资金</p>
                <p class="formula">{{ formatCurrency(currentTotalAssets) }} + {{ formatCurrency(currentInvestment) }} = {{ formatCurrency(newTotalAssets) }}</p>
              </div>
              <div class="step">
                <strong>2. 目标持仓计算</strong>
                <p>目标持仓 = 新总资产 × 目标权重</p>
              </div>
              <div class="step">
                <strong>3. 操作金额计算</strong>
                <p>操作金额 = 目标持仓 - 当前持仓</p>
              </div>
            </div>
          </el-card>
        </el-col>
        
        <el-col :span="16">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #1890ff; font-weight: bold;">统一计算基准</span>
            </template>
            <div class="calculation-basis">
              <p><strong>当前总资产定义：</strong></p>
              <ul>
                <li>所有ETF持仓市值</li>
                <li>证券账户内全部现金余额</li>
                <li>包含：国债预留现金、股息现金、网格回笼现金等</li>
              </ul>
              <p><strong>当期投入资金定义：</strong></p>
              <ul>
                <li>仅指本次操作从外部新增的定投资金</li>
              </ul>
              <div class="current-values" style="margin-top: 15px;">
                <el-tag type="info">当前总资产：{{ formatCurrency(currentTotalAssets) }}</el-tag>
                <el-tag type="success" style="margin-left: 10px;">新总资产：{{ formatCurrency(newTotalAssets) }}</el-tag>
              </div>
            </div>
          </el-card>
        </el-col>
      </el-row>
    </el-card>

    <!-- 再平衡操作详情 -->
    <el-card v-if="rebalanceOperations.length > 0" header="再平衡操作清单">
      <el-table :data="rebalanceOperations" stripe>
        <el-table-column prop="code" label="ETF代码" width="120" />
        <el-table-column prop="name" label="资产名称" />
        <el-table-column label="操作" width="100" align="center">
          <template #default="{ row }">
            <el-tag :type="row.operation === 'buy' ? 'success' : 'danger'">
              {{ row.operation === 'buy' ? '买入' : '卖出' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作金额" width="120" align="right">
          <template #default="{ row }">
            {{ formatCurrency(row.amount) }}
          </template>
        </el-table-column>
        <el-table-column label="操作数量" width="120" align="right">
          <template #default="{ row }">
            {{ row.quantity.toLocaleString() }}
          </template>
        </el-table-column>
        <el-table-column label="当前权重" width="120" align="center">
          <template #default="{ row }">
            {{ (row.currentWeight * 100).toFixed(1) }}%
          </template>
        </el-table-column>
        <el-table-column label="目标权重" width="120" align="center">
          <template #default="{ row }">
            {{ (row.targetWeight * 100).toFixed(1) }}%
          </template>
        </el-table-column>
        <el-table-column label="偏离" width="100" align="center">
          <template #default="{ row }">
            <span :class="{ 'positive': row.deviation > 0, 'negative': row.deviation < 0 }">
              {{ row.deviation > 0 ? '+' : '' }}{{ row.deviation.toFixed(1) }}%
            </span>
          </template>
        </el-table-column>
      </el-table>
      
      <div style="margin-top: 20px; text-align: center;">
        <el-button type="primary" size="large" @click="confirmRebalance">
          确认执行再平衡
        </el-button>
      </div>
    </el-card>

    <!-- 再平衡历史图表 -->
    <el-row :gutter="20" class="charts-row">
      <el-col :span="12">
        <el-card header="再平衡频率统计">
          <v-chart :option="rebalanceFrequencyChart" style="height: 300px;" />
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card header="再平衡操作金额分布">
          <v-chart :option="rebalanceAmountChart" style="height: 300px;" />
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Warning, Calendar, Star } from '@element-plus/icons-vue'
import { usePortfolioStore } from '../stores/portfolio'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { BarChart, PieChart } from 'echarts/charts'
import {
  TitleComponent,
  TooltipComponent,
  LegendComponent,
  GridComponent
} from 'echarts/components'
import VChart from 'vue-echarts'

// 注册必要的ECharts组件
use([
  CanvasRenderer,
  BarChart,
  PieChart,
  TitleComponent,
  TooltipComponent,
  LegendComponent,
  GridComponent
])

const portfolioStore = usePortfolioStore()

const holdings = computed(() => portfolioStore.holdings)
const portfolioStatus = computed(() => portfolioStore.portfolioStatus)
const rebalanceOperations = computed(() => portfolioStore.rebalanceOperations)

// A1 4.5节：当期投入资金设置
const currentInvestment = ref(7500) // 默认季度定投金额

// A1 4.3节：倾斜配置模式相关数据
const showTiltConfiguration = ref(false)
const tiltSimulationSteps = ref([
  { step: 1, etfName: '创业板ETF', amount: 3000, remaining: 4500, deviation: -0.05 },
  { step: 2, etfName: '纳指ETF', amount: 2500, remaining: 2000, deviation: -0.03 },
  { step: 3, etfName: '中证500ETF', amount: 1500, remaining: 500, deviation: -0.02 },
  { step: 4, etfName: '沪深300ETF', amount: 500, remaining: 0, deviation: -0.01 }
])
const finalNegativeDeviationChampion = ref({
  etfName: '创业板ETF',
  deviation: -0.05
})

// A1 4.5节：再平衡核心算法相关数据
const showRebalanceAlgorithm = ref(true)
const currentTotalAssets = ref(300000) // 模拟当前总资产
const newTotalAssets = computed(() => currentTotalAssets.value + currentInvestment.value)

const hasThresholdBreach = computed(() => {
  return holdings.value.some(h => h.isOutOfRange)
})

const isQuarterlyRebalanceDay = computed(() => {
  const today = new Date()
  const quarterlyDates = [
    new Date(today.getFullYear(), 3, 1),  // 4月1日
    new Date(today.getFullYear(), 6, 1),  // 7月1日
    new Date(today.getFullYear(), 9, 1)   // 10月1日
  ]
  return quarterlyDates.some(date => 
    date.getDate() === today.getDate() && 
    date.getMonth() === today.getMonth()
  )
})

const isAnnualRebalanceDay = computed(() => {
  const today = new Date()
  return today.getMonth() === 11 && today.getDate() === 30 // 12月30日
})

// A1 4.5节：设置默认投入资金
const setDefaultInvestment = () => {
  if (isQuarterlyRebalanceDay.value || isAnnualRebalanceDay.value) {
    currentInvestment.value = 7500
    ElMessage.success('已设置为季度定投金额：7,500元')
  } else if (hasThresholdBreach.value) {
    currentInvestment.value = 0
    ElMessage.success('已设置为阈值再平衡金额：0元')
  } else {
    currentInvestment.value = 7500
    ElMessage.success('已设置为默认定投金额：7,500元')
  }
}

// A1 4.5节：获取资金描述
const getInvestmentDescription = () => {
  if (currentInvestment.value === 0) return '阈值再平衡模式'
  if (currentInvestment.value === 7500) return '季度定投模式'
  return '自定义金额'
}

// A1 4.5节：获取资金警报类型
const getInvestmentAlertType = () => {
  if (currentInvestment.value === 0) return 'warning'
  if (currentInvestment.value === 7500) return 'success'
  return 'info'
}

const executeRebalance = async (type: string) => {
  try {
    // 根据再平衡类型设置资金
    if (type === 'threshold') {
      currentInvestment.value = 0
    } else if (type === 'quarterly' || type === 'annual') {
      currentInvestment.value = 7500
    }
    
    // 检查是否进入倾斜配置模式
    if (type === 'quarterly' && !hasThresholdBreach.value) {
      showTiltConfiguration.value = true
      showRebalanceAlgorithm.value = true
      ElMessage.info('进入倾斜配置模式，正在计算动态分配...')
    } else {
      showTiltConfiguration.value = false
      showRebalanceAlgorithm.value = true
    }
    
    await portfolioStore.executeRebalance(type)
    ElMessage.success(`再平衡计算完成，当期投入资金：${formatCurrency(currentInvestment.value)}`)
  } catch (error) {
    ElMessage.error('再平衡计算失败')
  }
}

const confirmRebalance = async () => {
  try {
    await ElMessageBox.confirm(
      '确认执行再平衡操作吗？此操作将实际进行交易。',
      '确认执行',
      {
        confirmButtonText: '确认执行',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    
    // 这里调用实际执行再平衡的API
    ElMessage.success('再平衡操作已执行')
  } catch (error) {
    // 用户取消操作
  }
}

const formatCurrency = (value: number) => {
  return `¥${(value / 10000).toFixed(2)}万`
}

// 图表配置（示例数据）
const rebalanceFrequencyChart = computed(() => ({
  tooltip: { trigger: 'axis' },
  xAxis: {
    type: 'category',
    data: ['阈值', '季度', '年度']
  },
  yAxis: { type: 'value', name: '次数' },
  series: [{
    name: '再平衡次数',
    type: 'bar',
    data: [5, 12, 3],
    itemStyle: {
      color: '#1890ff'
    }
  }]
}))

const rebalanceAmountChart = computed(() => ({
  tooltip: { trigger: 'item' },
  series: [{
    name: '操作金额',
    type: 'pie',
    radius: '50%',
    data: [
      { value: 75000, name: '买入操作' },
      { value: 45000, name: '卖出操作' }
    ],
    emphasis: {
      itemStyle: {
        shadowBlur: 10,
        shadowOffsetX: 0,
        shadowColor: 'rgba(0, 0, 0, 0.5)'
      }
    }
  }]
}))

onMounted(() => {
  portfolioStore.fetchHoldings()
})
</script>

<style scoped lang="scss">
.rebalance {
  .investment-setting {
    margin-bottom: 20px;
    padding: 15px;
    background-color: #f8f9fa;
    border-radius: 8px;
    
    .el-form-item {
      margin-bottom: 0;
    }
  }
  
  .tilt-configuration {
    margin: 20px 0;
    
    .tilt-simulation {
      h4 {
        color: #1890ff;
        margin-bottom: 15px;
      }
      
      .tilt-result {
        margin-top: 20px;
      }
    }
  }
  
  .rebalance-algorithm {
    margin: 20px 0;
    
    .algorithm-steps {
      .step {
        margin-bottom: 20px;
        padding: 10px;
        border-left: 3px solid #1890ff;
        background-color: #f0f8ff;
        
        .formula {
          color: #ff4d4f;
          font-weight: bold;
          margin-top: 5px;
        }
      }
    }
    
    .calculation-basis {
      ul {
        margin: 10px 0;
        padding-left: 20px;
        
        li {
          margin-bottom: 5px;
        }
      }
      
      .current-values {
        margin-top: 15px;
      }
    }
  }
  
  .rebalance-card {
    cursor: pointer;
    transition: all 0.3s;
    
    &:hover {
      transform: translateY(-2px);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    }
    
    .card-content {
      text-align: center;
      padding: 20px;
      
      h3 {
        margin: 15px 0 10px;
        color: #262626;
      }
      
      p {
        color: #8c8c8c;
        margin-bottom: 15px;
      }
    }
  }
  
  .charts-row {
    margin-top: 20px;
  }
  
  .positive {
    color: #52c41a;
  }
  
  .negative {
    color: #ff4d4f;
  }
}
</style>