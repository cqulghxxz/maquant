<template>
  <div class="warning-signal-container">
    <el-card header="警告信号管理">
      <el-alert
        title="警告信号说明"
        type="warning"
        description="警告信号表示需要关注但无需立即操作的情况。用户只需阅读记录，确认知晓即可。"
        show-icon
        :closable="false"
      />
      
      <div style="margin-top: 20px;">
        <h3>当前警告信号列表</h3>
        <el-table :data="warningSignals" style="width: 100%">
          <el-table-column prop="time" label="时间" width="180" />
          <el-table-column prop="type" label="类型" width="120" />
          <el-table-column prop="description" label="描述" />
          <el-table-column prop="status" label="状态" width="100">
            <template #default="{ row }">
              <el-tag :type="row.status === '已确认' ? 'success' : 'warning'">
                {{ row.status }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作" width="120">
            <template #default="{ row }">
              <el-button 
                v-if="row.status !== '已确认'" 
                type="primary" 
                size="small"
                @click="confirmWarning(row)"
              >
                确认知晓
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

// 警告信号数据
const warningSignals = ref([
  {
    id: 'WS001',
    time: '2024-01-15 15:30:00',
    type: '权重偏离',
    description: '510330.XSHG权重接近容忍区间上限',
    status: '待确认'
  },
  {
    id: 'WS002', 
    time: '2024-01-14 15:30:00',
    type: '市场波动',
    description: '创业板ETF近期波动率较高',
    status: '已确认'
  }
])

// 确认警告信号
const confirmWarning = (signal: any) => {
  signal.status = '已确认'
  ElMessage.success('警告信号已确认')
}
</script>

<style scoped>
.warning-signal-container {
  padding: 20px;
}
</style>