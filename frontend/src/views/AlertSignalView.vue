<!-- /root/services/maquant/frontend/src/views/AlertSignalView.vue -->
<template>
  <div class="alert-signal-container">
    <el-card header="报警信号管理">
      <el-alert
        title="报警信号说明"
        type="error"
        description="报警信号表示需要立即处理的重大风险情况。用户必须立即处理并反馈处理结果。"
        show-icon
        :closable="false"
      />
      
      <div style="margin-top: 20px;">
        <h3>当前报警信号列表</h3>
        <el-table :data="alertSignals" style="width: 100%">
          <el-table-column prop="time" label="时间" width="180" />
          <el-table-column prop="level" label="等级" width="100">
            <template #default="{ row }">
              <el-tag :type="row.level === '紧急' ? 'danger' : 'warning'">
                {{ row.level }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="description" label="描述" />
          <el-table-column prop="status" label="状态" width="100">
            <template #default="{ row }">
              <el-tag :type="row.status === '已处理' ? 'success' : 'danger'">
                {{ row.status }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作" width="120">
            <template #default="{ row }">
              <el-button 
                v-if="row.status !== '已处理'" 
                type="danger" 
                size="small"
                @click="handleAlert(row)"
              >
                立即处理
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { ElMessage } from 'element-plus'

// 报警信号数据
const alertSignals = ref([
  {
    id: 'AS001',
    time: '2024-01-15 15:30:00',
    level: '紧急',
    description: '组合整体回撤超过40%，触发流动性减仓阀',
    status: '待处理'
  }
])

// 处理报警信号
const handleAlert = (signal: any) => {
  signal.status = '已处理'
  ElMessage.success('报警信号已处理')
}
</script>

<style scoped>
.alert-signal-container {
  padding: 20px;
}
</style>