<template>
  <div class="rebalance">
    <!-- 再平衡类型选择 -->
    <el-card header="再平衡操作">
      <el-row :gutter="20">
        <el-col :span="8">
          <el-card shadow="hover" class="rebalance-card" @click="executeRebalance('threshold')">
            <div class="card-content">
              <el-icon size="48" color="#ff4d4f"><Warning /></el-icon>
              <h3>阈值再平衡</h3>
              <p>当资产权重突破容忍区间时执行</p>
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
              <el-tag v-if="isAnnualRebalanceDay" type="warning">今日执行</el-tag>
              <el-tag v-else type="info">等待执行</el-tag>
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
import { BarChart } from 'echarts/charts'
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
  TitleComponent,
  TooltipComponent,
  LegendComponent,
  GridComponent
])

const portfolioStore = usePortfolioStore()

const holdings = computed(() => portfolioStore.holdings)
const portfolioStatus = computed(() => portfolioStore.portfolioStatus)
const rebalanceOperations = computed(() => portfolioStore.rebalanceOperations)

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

const executeRebalance = async (type: string) => {
  try {
    await portfolioStore.executeRebalance(type)
    ElMessage.success(`再平衡计算完成`)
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
  .rebalance-card {
    cursor: pointer;
    transition: all 0.3s;
    
    &:hover {
      transform: translateY(-5px);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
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