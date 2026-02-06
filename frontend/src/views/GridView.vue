<template>
  <div class="grid">
    <!-- 网格策略概览 -->
    <el-card header="网格策略概览">
      <el-row :gutter="20">
        <el-col :span="6">
          <div class="grid-stat">
            <div class="stat-label">当前标的</div>
            <div class="stat-value">{{ gridStrategy?.targetETF || '--' }}</div>
          </div>
        </el-col>
        <el-col :span="6">
          <div class="grid-stat">
            <div class="stat-label">网格层级</div>
            <div class="stat-value">{{ gridStrategy?.gridLevels || '--' }}格</div>
          </div>
        </el-col>
        <el-col :span="6">
          <div class="grid-stat">
            <div class="stat-label">价格区间</div>
            <div class="stat-value">±{{ gridStrategy?.priceRange || '--' }}%</div>
          </div>
        </el-col>
        <el-col :span="6">
          <div class="grid-stat">
            <div class="stat-label">每格金额</div>
            <div class="stat-value">{{ formatCurrency(gridStrategy?.perGridAmount || 0) }}</div>
          </div>
        </el-col>
      </el-row>
      
      <el-row :gutter="20" style="margin-top: 20px;">
        <el-col :span="8">
          <el-tag :type="getStatusType(gridStrategy?.status)" size="large">
            状态: {{ getStatusText(gridStrategy?.status) }}
          </el-tag>
        </el-col>
        <el-col :span="8">
          <div class="grid-stat">
            <div class="stat-label">开始日期</div>
            <div class="stat-value">{{ gridStrategy?.startDate || '--' }}</div>
          </div>
        </el-col>
        <el-col :span="8">
          <div class="grid-stat">
            <div class="stat-label">累计收益</div>
            <div class="stat-value" :class="{ 'positive': (gridStrategy?.totalProfit || 0) > 0 }">
              {{ formatCurrency(gridStrategy?.totalProfit || 0) }}
            </div>
          </div>
        </el-col>
      </el-row>
    </el-card>

    <!-- 网格策略图表 -->
    <el-row :gutter="20" class="charts-row">
      <el-col :span="12">
        <el-card header="网格价格分布">
          <v-chart :option="gridPriceChart" style="height: 400px;" />
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card header="网格交易记录">
          <v-chart :option="gridTradeChart" style="height: 400px;" />
        </el-card>
      </el-col>
    </el-row>

    <!-- 网格策略操作 -->
    <el-card header="网格策略操作">
      <el-row :gutter="20">
        <el-col :span="12">
          <el-button 
            type="primary" 
            size="large" 
            :disabled="gridStrategy?.status === 'running'"
            @click="initializeGrid"
          >
            初始化网格
          </el-button>
          <div style="margin-top: 10px; color: #8c8c8c; font-size: 12px;">
            在季度再平衡日初始化新的网格策略
          </div>
        </el-col>
        <el-col :span="12">
          <el-button 
            type="warning" 
            size="large" 
            :disabled="gridStrategy?.status !== 'running'"
            @click="stopGrid"
          >
            停止网格
          </el-button>
          <div style="margin-top: 10px; color: #8c8c8c; font-size: 12px;">
            提前终止当前网格策略
          </div>
        </el-col>
      </el-row>
    </el-card>

    <!-- 网格策略说明 -->
    <el-card header="网格策略说明">
      <el-collapse>
        <el-collapse-item title="网格策略定位">
          <p>网格策略是主组合下的战术执行单元，其唯一使命是利用市场波动服务于主组合的长期战略资产配置目标。</p>
          <p><strong>最高原则：有组合兜底收编，就绝对不允许网格自立门户！</strong></p>
        </el-collapse-item>
        <el-collapse-item title="标的遴选铁律">
          <p>在季度再平衡日，当主组合进入"倾斜配置"模式时，系统通过动态模拟分配循环确定出资源投入的最终优先级。</p>
          <p>在此模拟循环结束后的资产状态下，"目标权重 - 当前权重"值最大的那只权益类ETF，即被遴选为本季度网格标的。</p>
        </el-collapse-item>
        <el-collapse-item title="破网兜底机制">
          <p>当价格跌至网格下沿并完成最终买入时，视为"破网"。</p>
          <p>立即将网格的所有持仓与现金合并回主组合，本次网格运行终止。</p>
          <p>网格的"失败"(破网)，正是主组合的胜利——成功进行了一次大规模、低成本、自动化的定向补仓。</p>
        </el-collapse-item>
      </el-collapse>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { usePortfolioStore } from '../stores/portfolio'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { LineChart, BarChart } from 'echarts/charts'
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
  TitleComponent,
  TooltipComponent,
  LegendComponent,
  GridComponent
])

const portfolioStore = usePortfolioStore()

const gridStrategy = computed(() => portfolioStore.gridStrategy)

const getStatusType = (status?: string) => {
  switch (status) {
    case 'running': return 'success'
    case 'broken': return 'info'
    case 'pending': return 'warning'
    default: return 'info'
  }
}

const getStatusText = (status?: string) => {
  switch (status) {
    case 'running': return '运行中'
    case 'broken': return '已破网'
    case 'pending': return '待初始化'
    default: return '未配置'
  }
}

const initializeGrid = async () => {
  try {
    await ElMessageBox.confirm(
      '确认初始化网格策略吗？此操作将在季度再平衡日执行。',
      '初始化网格',
      { confirmButtonText: '确认', cancelButtonText: '取消' }
    )
    ElMessage.success('网格策略初始化成功')
  } catch (error) {
    // 用户取消操作
  }
}

const stopGrid = async () => {
  try {
    await ElMessageBox.confirm(
      '确认停止当前网格策略吗？持仓将合并回主组合。',
      '停止网格',
      { confirmButtonText: '确认', cancelButtonText: '取消', type: 'warning' }
    )
    ElMessage.success('网格策略已停止')
  } catch (error) {
    // 用户取消操作
  }
}

const formatCurrency = (value: number) => {
  return `¥${(value / 10000).toFixed(2)}万`
}

// 网格价格分布图表
const gridPriceChart = computed(() => ({
  tooltip: { trigger: 'axis' },
  xAxis: {
    type: 'category',
    data: ['-15%', '-10%', '-5%', '当前', '+5%', '+10%', '+15%']
  },
  yAxis: { type: 'value', name: '价格' },
  series: [{
    name: '网格价格',
    type: 'line',
    data: [8.5, 9.0, 9.5, 10.0, 10.5, 11.0, 11.5],
    markPoint: {
      data: [
        { type: 'max', name: '最高' },
        { type: 'min', name: '最低' }
      ]
    },
    lineStyle: { color: '#1890ff' },
    itemStyle: { color: '#1890ff' }
  }]
}))

// 网格交易记录图表
const gridTradeChart = computed(() => ({
  tooltip: { trigger: 'axis' },
  legend: { data: ['买入', '卖出'] },
  xAxis: {
    type: 'category',
    data: ['1月', '2月', '3月', '4月', '5月', '6月']
  },
  yAxis: { type: 'value', name: '交易金额' },
  series: [
    {
      name: '买入',
      type: 'bar',
      data: [1500, 3000, 4500, 1500, 3000, 4500],
      itemStyle: { color: '#52c41a' }
    },
    {
      name: '卖出',
      type: 'bar',
      data: [0, 1500, 3000, 4500, 1500, 3000],
      itemStyle: { color: '#ff4d4f' }
    }
  ]
}))

onMounted(() => {
  portfolioStore.fetchGridStrategy()
})
</script>

<style scoped lang="scss">
.grid {
  .grid-stat {
    text-align: center;
    padding: 20px;
    border-radius: 8px;
    background: #fafafa;
    
    .stat-label {
      font-size: 14px;
      color: #8c8c8c;
      margin-bottom: 8px;
    }
    
    .stat-value {
      font-size: 24px;
      font-weight: bold;
      color: #262626;
      
      &.positive {
        color: #52c41a;
      }
    }
  }
  
  .charts-row {
    margin: 20px 0;
  }
  
  .positive {
    color: #52c41a;
  }
}
</style>