<template>
  <el-timeline>
    <el-timeline-item
      v-for="(alert, index) in alerts"
      :key="index"
      :timestamp="alert.timestamp"
      :type="getAlertType(alert.level)"
      placement="top"
    >
      <el-card shadow="hover">
        <template #header>
          <div class="alert-header">
            <span class="alert-title">{{ alert.title }}</span>
            <el-tag :type="getAlertType(alert.level)" size="small">
              {{ alert.level }}
            </el-tag>
          </div>
        </template>
        <p>{{ alert.description }}</p>
        <div class="alert-actions">
          <el-button type="primary" size="small" @click="$emit('view', alert)">
            查看详情
          </el-button>
          <el-button size="small" @click="$emit('markRead', alert)">
            标记已读
          </el-button>
        </div>
      </el-card>
    </el-timeline-item>
  </el-timeline>
</template>

<script setup lang="ts">
interface Alert {
  id: number
  title: string
  description: string
  level: string
  timestamp: string
  read: boolean
}

interface Props {
  alerts: Alert[]
}

defineProps<Props>()
defineEmits(['view', 'markRead'])

const getAlertType = (level: string) => {
  switch (level) {
    case '高危': return 'danger'
    case '警告': return 'warning'
    case '中等': return 'warning'
    case '信息': return 'info'
    default: return 'info'
  }
}
</script>

<style scoped lang="scss">
.alert-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  
  .alert-title {
    font-weight: bold;
  }
}

.alert-actions {
  margin-top: 10px;
}
</style>
