<template>
  <el-table :data="data" style="width: 100%">
    <el-table-column prop="etfCode" label="ETF代码" width="120" />
    <el-table-column prop="etfName" label="资产名称" />
    <el-table-column label="当前权重" width="120">
      <template #default="{ row }">
        {{ (row.currentWeight * 100).toFixed(1) }}%
      </template>
    </el-table-column>
    <el-table-column label="目标权重" width="120">
      <template #default="{ row }">
        {{ (row.targetWeight * 100).toFixed(1) }}%
      </template>
    </el-table-column>
    <el-table-column label="偏离幅度" width="120">
      <template #default="{ row }">
        <span :class="getDeviationClass(row.deviation)">
          {{ (row.deviation * 100).toFixed(1) }}%
        </span>
      </template>
    </el-table-column>
    <el-table-column label="容忍区间" width="150">
      <template #default="{ row }">
        {{ (row.minWeight * 100).toFixed(1) }}% - {{ (row.maxWeight * 100).toFixed(1) }}%
      </template>
    </el-table-column>
    <el-table-column label="风险状态" width="120">
      <template #default="{ row }">
        <el-tag :type="getRiskType(row.deviation)" size="small">
          {{ getRiskStatus(row.deviation) }}
        </el-tag>
      </template>
    </el-table-column>
    <el-table-column label="操作">
      <template #default="{ row }">
        <el-button 
          v-if="Math.abs(row.deviation) > 0.05" 
          type="primary" 
          size="small"
          @click="$emit('rebalance', row)"
        >
          立即再平衡
        </el-button>
      </template>
    </el-table-column>
  </el-table>
</template>

<script setup lang="ts">
interface DeviationItem {
  etfCode: string
  etfName: string
  currentWeight: number
  targetWeight: number
  minWeight: number
  maxWeight: number
  deviation: number
}

interface Props {
  data: DeviationItem[]
}

defineProps<Props>()
defineEmits(['rebalance'])

const getDeviationClass = (deviation: number) => {
  const absDeviation = Math.abs(deviation)
  if (absDeviation > 0.05) return 'deviation-high'
  if (absDeviation > 0.02) return 'deviation-medium'
  return 'deviation-low'
}

const getRiskType = (deviation: number) => {
  const absDeviation = Math.abs(deviation)
  if (absDeviation > 0.05) return 'danger'
  if (absDeviation > 0.02) return 'warning'
  return 'success'
}

const getRiskStatus = (deviation: number) => {
  const absDeviation = Math.abs(deviation)
  if (absDeviation > 0.05) return '高风险'
  if (absDeviation > 0.02) return '中风险'
  return '低风险'
}
</script>

<style scoped lang="scss">
.deviation-high {
  color: #ff4d4f;
  font-weight: bold;
}

.deviation-medium {
  color: #faad14;
  font-weight: bold;
}

.deviation-low {
  color: #52c41a;
}
</style>
