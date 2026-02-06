<template>
  <div class="dashboard">
    <!-- 关键指标卡片 -->
    <el-row :gutter="20" class="metrics-row">
      <el-col :span="6">
        <el-card class="metric-card">
          <div class="metric-content">
            <div class="metric-icon total-assets">
              <el-icon><Money /></el-icon>
            </div>
            <div class="metric-info">
              <div class="metric-value">{{ formatCurrency(portfolioStatus.totalAssets) }}</div>
              <div class="metric-label">总资产</div>
            </div>
          </div>
        </el-card>
      </el-col>
      
      <el-col :span="6">
        <el-card class="metric-card">
          <div class="metric-content">
            <div class="metric-icon cash">
              <el-icon><Wallet /></el-icon>
            </div>
            <div class="metric-info">
              <div class="metric-value">{{ formatCurrency(portfolioStatus.cashBalance) }}</div>
              <div class="metric-label">现金余额</div>
            </div>
          </div>
        </el-card>
      </el-col>
      
      <el-col :span="6">
        <el-card class="metric-card">
          <div class="metric-content">
            <div class="metric-icon deviation">
              <el-icon><TrendCharts /></el-icon>
            </div>
            <div class="metric-info">
              <div class="metric-value" :class="{ 'warning': maxDeviation > 5 }">
                {{ maxDeviation.toFixed(1) }}%
              </div>
              <div class="metric-label">最大偏离</div>
            </div>
          </div>
        </el-card>
      </el-col>
      
      <el-col :span="6">
        <el-card class="metric-card">
          <div class="metric-content">
            <div class="metric-icon next-rebalance">
              <el-icon><Clock /></el-icon>
            </div>
            <div class="metric-info">
              <div class="metric-value">{{ daysToRebalance }}天</div>
              <div class="metric-label">下次再平衡</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <!-- 资产配置图表 -->
    <el-row :gutter="20" class="charts-row">
      <el-col :span="12">
        <el-card header="资产配置现状">
          <v-chart :option="assetAllocationChart" style="height: 300px;" />
        </el-card>
      </el-col>
      
      <el-col :span="12">
        <el-card header="权重偏离监控">
          <v-chart :option="deviationChart" style="height: 300px;" />
        </el-card>
      </el-col>
    </el-row>

    <!-- 近期操作提醒 -->
    <el-card header="操作提醒" class="alerts-card">
      <el-alert
        v-if="hasThresholdBreach"
        title="权重突破容忍区间"
        type="warning"
        description="检测到资产权重超出容忍范围，建议执行阈值再平衡"
        show-icon
        closable
      />
      <el-alert
        v-if="isRebalanceDay"
        title="季度定投再平衡日"
        type="success"
        description="今日是季度定投再平衡日，请执行再平衡操作"
        show-icon
        closable
      />
      <el-alert
        v-if="gridStatus === 'broken'"
        title="网格策略破网"
        type="info"
        description="网格策略已破网，持仓已合并回主组合"
        show-icon
        closable
      />
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { usePortfolioStore } from '../stores/portfolio'
import { Money, Wallet, TrendCharts, Clock } from '@element-plus/icons-vue'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { PieChart, BarChart } from 'echarts/charts'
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
  PieChart,
  BarChart,
  TitleComponent,
  TooltipComponent,
  LegendComponent,
  GridComponent
])

const portfolioStore = usePortfolioStore()

const portfolioStatus = computed(() => portfolioStore.portfolioStatus)
const holdings = computed(() => portfolioStore.holdings)
const gridStrategy = computed(() => portfolioStore.gridStrategy)

const maxDeviation = computed(() => {
  return Math.max(...holdings.value.map(h => Math.abs(h.deviation)))
})

const daysToRebalance = computed(() => {
  const nextDate = new Date(portfolioStatus.value.nextRebalanceDate)
  const today = new Date()
  const diffTime = nextDate.getTime() - today.getTime()
  return Math.ceil(diffTime / (1000 * 60 * 60 * 24))
})

const hasThresholdBreach = computed(() => {
  return holdings.value.some(h => h.isOutOfRange)
})

const isRebalanceDay = computed(() => {
  return daysToRebalance.value === 0
})

const gridStatus = computed(() => gridStrategy.value?.status)

const formatCurrency = (value: number) => {
  return `¥${(value / 10000).toFixed(2)}万`
}

// ECharts配置
const assetAllocationChart = computed(() => ({
  tooltip: {
    trigger: 'item',
    formatter: '{a} <br/>{b}: {c} ({d}%)'
  },
  legend: {
    orient: 'vertical',
    right: 10,
    top: 'center'
  },
  series: [{
    name: '资产配置',
    type: 'pie',
    radius: ['40%', '70%'],
    avoidLabelOverlap: false,
    itemStyle: {
      borderColor: '#fff',
      borderWidth: 2
    },
    label: {
      show: false,
      position: 'center'
    },
    emphasis: {
      label: {
        show: true,
        fontSize: 18,
        fontWeight: 'bold'
      }
    },
    data: holdings.value.map(h => ({
      value: h.marketValue,
      name: h.name
    }))
  }]
}))

const deviationChart = computed(() => ({
  tooltip: {
    trigger: 'axis',
    axisPointer: {
      type: 'shadow'
    }
  },
  xAxis: {
    type: 'category',
    data: holdings.value.map(h => h.name)
  },
  yAxis: {
    type: 'value',
    name: '偏离百分比(%)'
  },
  series: [{
    name: '权重偏离',
    type: 'bar',
    data: holdings.value.map(h => h.deviation),
    itemStyle: {
      color: (params: any) => {
        const deviation = Math.abs(params.value)
        if (deviation > 5) return '#ff4d4f'
        if (deviation > 2) return '#faad14'
        return '#52c41a'
      }
    }
  }]
}))

onMounted(() => {
  portfolioStore.fetchHoldings()
  portfolioStore.fetchGridStrategy()
})
</script>

<style scoped lang="scss">
.dashboard {
  .metrics-row {
    margin-bottom: 20px;
    
    .metric-card {
      .metric-content {
        display: flex;
        align-items: center;
        
        .metric-icon {
          width: 60px;
          height: 60px;
          border-radius: 8px;
          display: flex;
          align-items: center;
          justify-content: center;
          margin-right: 15px;
          font-size: 24px;
          color: white;
          
          &.total-assets { background: #1890ff; }
          &.cash { background: #52c41a; }
          &.deviation { background: #faad14; }
          &.next-rebalance { background: #722ed1; }
        }
        
        .metric-info {
          .metric-value {
            font-size: 24px;
            font-weight: bold;
            margin-bottom: 5px;
            
            &.warning {
              color: #ff4d4f;
            }
          }
          
          .metric-label {
            color: #8c8c8c;
            font-size: 14px;
          }
        }
      }
    }
  }
  
  .charts-row {
    margin-bottom: 20px;
  }
  
  .alerts-card {
    :deep(.el-alert) {
      margin-bottom: 10px;
      
      &:last-child {
        margin-bottom: 0;
      }
    }
  }
}
</style>