<template>
  <div class="history">
    <!-- 交易历史统计 -->
    <el-card header="交易历史统计">
      <el-row :gutter="20">
        <el-col :span="6">
          <div class="stat-card">
            <div class="stat-icon"><el-icon><ShoppingCart /></el-icon></div>
            <div class="stat-info">
              <div class="stat-value">{{ totalTrades }}</div>
              <div class="stat-label">总交易次数</div>
            </div>
          </div>
        </el-col>
        <el-col :span="6">
          <div class="stat-card">
            <div class="stat-icon"><el-icon><TrendCharts /></el-icon></div>
            <div class="stat-info">
              <div class="stat-value">{{ formatCurrency(totalAmount) }}</div>
              <div class="stat-label">总交易金额</div>
            </div>
          </div>
        </el-col>
        <el-col :span="6">
          <div class="stat-card">
            <div class="stat-icon"><el-icon><Money /></el-icon></div>
            <div class="stat-info">
              <div class="stat-value">{{ formatCurrency(totalProfit) }}</div>
              <div class="stat-label">累计收益</div>
            </div>
          </div>
        </el-col>
        <el-col :span="6">
          <div class="stat-card">
            <div class="stat-icon"><el-icon><PieChart /></el-icon></div>
            <div class="stat-info">
              <div class="stat-value">{{ successRate }}%</div>
              <div class="stat-label">交易成功率</div>
            </div>
          </div>
        </el-col>
      </el-row>
    </el-card>

    <!-- 交易历史表格 -->
    <el-card header="交易历史记录">
      <el-table :data="tradeRecords" style="width: 100%" stripe>
        <el-table-column prop="date" label="交易日期" width="120" />
        <el-table-column prop="code" label="ETF代码" width="120" />
        <el-table-column prop="name" label="资产名称" />
        <el-table-column label="操作类型" width="100" align="center">
          <template #default="{ row }">
            <el-tag :type="row.operation === 'buy' ? 'success' : 'danger'">
              {{ row.operation === 'buy' ? '买入' : '卖出' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="交易类型" width="120" align="center">
          <template #default="{ row }">
            <el-tag :type="getTradeTypeTag(row.type)">
              {{ getTradeTypeText(row.type) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="数量" width="120" align="right">
          <template #default="{ row }">
            {{ row.quantity.toLocaleString() }}
          </template>
        </el-table-column>
        <el-table-column label="价格" width="100" align="right">
          <template #default="{ row }">
            {{ row.price.toFixed(3) }}
          </template>
        </el-table-column>
        <el-table-column label="金额" width="120" align="right">
          <template #default="{ row }">
            {{ formatCurrency(row.amount) }}
          </template>
        </el-table-column>
      </el-table>
      
      <div style="margin-top: 20px; text-align: center;">
        <el-pagination
          v-model:current-page="currentPage"
          v-model:page-size="pageSize"
          :page-sizes="[10, 20, 50, 100]"
          :total="totalRecords"
          layout="total, sizes, prev, pager, next, jumper"
        />
      </div>
    </el-card>

    <!-- 交易分析图表 -->
    <el-row :gutter="20" class="charts-row">
      <el-col :span="12">
        <el-card header="月度交易统计">
          <v-chart :option="monthlyTradeChart" style="height: 300px;" />
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card header="交易类型分布">
          <v-chart :option="tradeTypeChart" style="height: 300px;" />
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { ShoppingCart, TrendCharts, Money, PieChart } from '@element-plus/icons-vue'
import type { TradeRecord } from '../types'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { LineChart, BarChart, PieChart as EChartsPieChart } from 'echarts/charts'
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
  LineChart,
  BarChart,
  EChartsPieChart,
  TitleComponent,
  TooltipComponent,
  LegendComponent,
  GridComponent
])

// 分页参数
const currentPage = ref(1)
const pageSize = ref(10)

// 模拟交易记录数据
const tradeRecords = ref<TradeRecord[]>([
  {
    id: '1',
    date: '2024-01-15',
    code: '510330.XSHG',
    name: '沪深300ETF',
    operation: 'buy',
    quantity: 1000,
    price: 3.85,
    amount: 3850,
    type: 'rebalance'
  },
  {
    id: '2',
    date: '2024-01-10',
    code: '159915.XSHE',
    name: '创业板ETF',
    operation: 'sell',
    quantity: 500,
    price: 2.45,
    amount: 1225,
    type: 'grid'
  },
  {
    id: '3',
    date: '2024-01-05',
    code: '510500.XSHG',
    name: '中证500ETF',
    operation: 'buy',
    quantity: 800,
    price: 5.67,
    amount: 4536,
    type: 'rebalance'
  },
  {
    id: '4',
    date: '2023-12-30',
    code: '513100.XSHG',
    name: '纳指ETF',
    operation: 'buy',
    quantity: 200,
    price: 12.34,
    amount: 2468,
    type: 'annual'
  },
  {
    id: '5',
    date: '2023-12-20',
    code: '159920.XSHE',
    name: '恒生ETF',
    operation: 'sell',
    quantity: 300,
    price: 1.23,
    amount: 369,
    type: 'grid'
  }
])

// 计算统计信息
const totalTrades = computed(() => tradeRecords.value.length)
const totalAmount = computed(() => tradeRecords.value.reduce((sum, record) => sum + record.amount, 0))
const totalProfit = computed(() => {
  const buyAmount = tradeRecords.value
    .filter(r => r.operation === 'buy')
    .reduce((sum, r) => sum + r.amount, 0)
  const sellAmount = tradeRecords.value
    .filter(r => r.operation === 'sell')
    .reduce((sum, r) => sum + r.amount, 0)
  return sellAmount - buyAmount
})
const successRate = computed(() => Math.round((tradeRecords.value.filter(r => r.operation === 'sell').length / totalTrades.value) * 100))
const totalRecords = computed(() => tradeRecords.value.length)

// 交易类型标签
const getTradeTypeTag = (type: string) => {
  switch (type) {
    case 'rebalance': return 'primary'
    case 'grid': return 'success'
    case 'annual': return 'warning'
    case 'manual': return 'info'
    default: return 'info'
  }
}

const getTradeTypeText = (type: string) => {
  switch (type) {
    case 'rebalance': return '再平衡'
    case 'grid': return '网格策略'
    case 'annual': return '年度再平衡'
    case 'manual': return '手动操作'
    default: return type
  }
}

const formatCurrency = (value: number) => {
  return `¥${value.toLocaleString()}`
}

// 图表配置
const monthlyTradeChart = computed(() => ({
  tooltip: { trigger: 'axis' },
  legend: { data: ['买入', '卖出'] },
  xAxis: {
    type: 'category',
    data: ['1月', '2月', '3月', '4月', '5月', '6月', '7月', '8月', '9月', '10月', '11月', '12月']
  },
  yAxis: { type: 'value', name: '交易金额' },
  series: [
    {
      name: '买入',
      type: 'bar',
      data: [7500, 6000, 4500, 7500, 6000, 4500, 7500, 6000, 4500, 7500, 6000, 4500],
      itemStyle: { color: '#52c41a' }
    },
    {
      name: '卖出',
      type: 'bar',
      data: [0, 1500, 3000, 0, 1500, 3000, 0, 1500, 3000, 0, 1500, 3000],
      itemStyle: { color: '#ff4d4f' }
    }
  ]
}))

const tradeTypeChart = computed(() => ({
  tooltip: { trigger: 'item' },
  series: [{
    name: '交易类型',
    type: 'pie',
    radius: '50%',
    data: [
      { value: 12, name: '再平衡' },
      { value: 8, name: '网格策略' },
      { value: 3, name: '年度再平衡' },
      { value: 2, name: '手动操作' }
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
  // 这里可以调用API获取真实的交易记录
})
</script>

<style scoped lang="scss">
.history {
  .stat-card {
    display: flex;
    align-items: center;
    padding: 20px;
    background: #fafafa;
    border-radius: 8px;
    
    .stat-icon {
      width: 60px;
      height: 60px;
      background: #1890ff;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      margin-right: 15px;
      font-size: 24px;
      color: white;
    }
    
    .stat-info {
      .stat-value {
        font-size: 24px;
        font-weight: bold;
        margin-bottom: 5px;
      }
      
      .stat-label {
        color: #8c8c8c;
        font-size: 14px;
      }
    }
  }
  
  .charts-row {
    margin-top: 20px;
  }
}
</style>