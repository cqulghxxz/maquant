<template>
  <div class="portfolio">
    <!-- 战略资产配置表格 -->
    <el-card header="战略资产配置">
      <el-table :data="assetConfigs" style="width: 100%" stripe>
        <el-table-column prop="code" label="ETF代码" width="120" />
        <el-table-column prop="name" label="资产名称" />
        <el-table-column prop="category" label="类别" width="120" />
        <el-table-column label="目标权重" width="120" align="center">
          <template #default="{ row }">
            <span class="weight-value">{{ (row.targetWeight * 100).toFixed(1) }}%</span>
          </template>
        </el-table-column>
        <el-table-column label="容忍区间" width="180" align="center">
          <template #default="{ row }">
            <span class="tolerance-range">
              {{ (row.minWeight * 100).toFixed(1) }}% - {{ (row.maxWeight * 100).toFixed(1) }}%
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="description" label="说明" />
      </el-table>
    </el-card>

    <!-- 图表展示 -->
    <el-row :gutter="20" class="portfolio-charts">
      <el-col :span="12">
        <el-card header="当前持仓分布">
          <v-chart :option="currentAllocationChart" style="height: 400px;" />
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card header="目标 vs 实际权重">
          <v-chart :option="targetVsActualChart" style="height: 400px;" />
        </el-card>
      </el-col>
    </el-row>

    <!-- 持仓详情表格 -->
    <el-card header="持仓详情">
      <el-table :data="holdings" style="width: 100%" stripe>
        <el-table-column prop="code" label="ETF代码" width="120" />
        <el-table-column prop="name" label="资产名称" />
        <el-table-column label="当前权重" width="120" align="center">
          <template #default="{ row }">
            <span :class="{ 'warning': row.isOutOfRange }">
              {{ (row.currentWeight * 100).toFixed(1) }}%
            </span>
          </template>
        </el-table-column>
        <el-table-column label="目标权重" width="120" align="center">
          <template #default="{ row }">
            {{ (row.targetWeight * 100).toFixed(1) }}%
          </template>
        </el-table-column>
        <el-table-column label="偏离" width="100" align="center">
          <template #default="{ row }">
            <span :class="{ 
              'positive': row.deviation > 0, 
              'negative': row.deviation < 0,
              'warning': row.isOutOfRange 
            }">
              {{ row.deviation > 0 ? '+' : '' }}{{ row.deviation.toFixed(1) }}%
            </span>
          </template>
        </el-table-column>
        <el-table-column label="市值" width="120" align="right">
          <template #default="{ row }">
            {{ formatCurrency(row.marketValue) }}
          </template>
        </el-table-column>
        <el-table-column label="持仓数量" width="120" align="right">
          <template #default="{ row }">
            {{ row.quantity.toLocaleString() }}
          </template>
        </el-table-column>
        <el-table-column label="当前价格" width="120" align="right">
          <template #default="{ row }">
            {{ row.price.toFixed(3) }}
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { usePortfolioStore } from '../stores/portfolio'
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

const assetConfigs = computed(() => portfolioStore.assetConfigs)
const holdings = computed(() => portfolioStore.holdings)

const currentAllocationChart = computed(() => ({
  tooltip: { 
    trigger: 'item',
    formatter: '{a}<br/>{b}: {c} ({d}%)'
  },
  legend: {
    orient: 'vertical',
    right: 10,
    top: 'center'
  },
  series: [{
    name: '当前持仓',
    type: 'pie',
    radius: '50%',
    data: holdings.value.map(h => ({
      value: h.marketValue,
      name: h.name,
      itemStyle: {
        color: h.isOutOfRange ? '#ff4d4f' : null
      }
    })),
    emphasis: {
      itemStyle: {
        shadowBlur: 10,
        shadowOffsetX: 0,
        shadowColor: 'rgba(0, 0, 0, 0.5)'
      }
    }
  }]
}))

const targetVsActualChart = computed(() => ({
  tooltip: { 
    trigger: 'axis',
    axisPointer: { type: 'shadow' }
  },
  legend: {
    data: ['目标权重', '实际权重']
  },
  grid: {
    left: '3%',
    right: '4%',
    bottom: '3%',
    containLabel: true
  },
  xAxis: {
    type: 'category',
    data: holdings.value.map(h => h.name)
  },
  yAxis: {
    type: 'value',
    name: '权重(%)',
    axisLabel: {
      formatter: '{value}%'
    }
  },
  series: [
    {
      name: '目标权重',
      type: 'bar',
      data: holdings.value.map(h => h.targetWeight * 100),
      itemStyle: {
        color: '#1890ff'
      }
    },
    {
      name: '实际权重',
      type: 'bar',
      data: holdings.value.map(h => h.currentWeight * 100),
      itemStyle: {
        color: (params: any) => {
          const holding = holdings.value[params.dataIndex]
          return holding.isOutOfRange ? '#ff4d4f' : '#52c41a'
        }
      }
    }
  ]
}))

const formatCurrency = (value: number) => {
  return `¥${(value / 10000).toFixed(2)}万`
}

onMounted(() => {
  portfolioStore.fetchAssetConfigs()
  portfolioStore.fetchHoldings()
})
</script>

<style scoped lang="scss">
.portfolio {
  .weight-value {
    font-weight: bold;
    color: #1890ff;
  }
  
  .tolerance-range {
    color: #8c8c8c;
    font-size: 12px;
  }
  
  .portfolio-charts {
    margin: 20px 0;
  }
  
  .positive {
    color: #52c41a;
  }
  
  .negative {
    color: #ff4d4f;
  }
  
  .warning {
    color: #ff4d4f;
    font-weight: bold;
  }
}
</style>