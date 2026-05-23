<template>
  <el-card class="risk-card">
    <div class="risk-content">
      <div class="risk-icon" :class="iconClass">
        <el-icon><component :is="icon" /></el-icon>
      </div>
      <div class="risk-info">
        <div class="risk-value">{{ value }}</div>
        <div class="risk-label">{{ label }}</div>
      </div>
    </div>
  </el-card>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  value: number | string
  label: string
  type: 'high-risk' | 'medium-risk' | 'low-risk' | 'total-risk'
  icon: any
}

const props = defineProps<Props>()

const iconClass = computed(() => props.type)
</script>

<style scoped lang="scss">
.risk-card {
  .risk-content {
    display: flex;
    align-items: center;
    
    .risk-icon {
      width: 60px;
      height: 60px;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      margin-right: 15px;
      font-size: 24px;
      color: white;
      
      &.high-risk { background: #ff4d4f; }
      &.medium-risk { background: #faad14; }
      &.low-risk { background: #52c41a; }
      &.total-risk { background: #1890ff; }
    }
    
    .risk-info {
      .risk-value {
        font-size: 24px;
        font-weight: bold;
        margin-bottom: 5px;
      }
      
      .risk-label {
        color: #8c8c8c;
        font-size: 14px;
      }
    }
  }
}
</style>
