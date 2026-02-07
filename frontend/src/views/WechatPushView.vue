<template>
  <div class="wechat-push-container">
    <el-card header="微信推送服务" class="push-service-card">
      <!-- 推送服务状态 -->
      <el-row :gutter="20" class="service-status">
        <el-col :span="12">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #1890ff; font-weight: bold;">推送服务状态</span>
            </template>
            <div class="status-content">
              <el-tag :type="pushServiceStatus ? 'success' : 'danger'" size="large">
                {{ pushServiceStatus ? '运行中' : '已停止' }}
              </el-tag>
              <div class="status-info">
                <p><strong>最后推送时间：</strong>{{ lastPushTime }}</p>
                <p><strong>今日推送次数：</strong>{{ todayPushCount }} 次</p>
              </div>
              <el-button 
                :type="pushServiceStatus ? 'danger' : 'success'" 
                @click="togglePushService"
                style="margin-top: 10px;"
              >
                {{ pushServiceStatus ? '停止服务' : '启动服务' }}
              </el-button>
            </div>
          </el-card>
        </el-col>
        
        <el-col :span="12">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #1890ff; font-weight: bold;">推送配置</span>
            </template>
            <el-form :model="pushConfig" label-width="120px">
              <el-form-item label="推送时间">
                <el-time-picker
                  v-model="pushConfig.pushTime"
                  placeholder="选择推送时间"
                  format="HH:mm"
                  value-format="HH:mm"
                />
              </el-form-item>
              <el-form-item label="推送级别">
                <el-select v-model="pushConfig.pushLevel" placeholder="选择推送级别">
                  <el-option label="仅关键信号" value="critical" />
                  <el-option label="重要信号" value="important" />
                  <el-option label="所有信号" value="all" />
                </el-select>
              </el-form-item>
              <el-form-item>
                <el-button type="primary" @click="savePushConfig">保存配置</el-button>
              </el-form-item>
            </el-form>
          </el-card>
        </el-col>
      </el-row>

      <!-- 信号推送历史 -->
      <el-card header="信号推送历史" class="push-history" style="margin-top: 20px;">
        <el-table :data="pushHistory" style="width: 100%">
          <el-table-column prop="time" label="推送时间" width="180" />
          <el-table-column prop="type" label="信号类型" width="120">
            <template #default="{ row }">
              <el-tag :type="getSignalTypeTag(row.type)">{{ row.type }}</el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="content" label="推送内容" />
          <el-table-column prop="status" label="状态" width="100">
            <template #default="{ row }">
              <el-tag :type="row.status === '已发送' ? 'success' : 'warning'">
                {{ row.status }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作" width="120">
            <template #default="{ row }">
              <el-button size="small" @click="resendPush(row)" v-if="row.status !== '已发送'">
                重发
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-card>

      <!-- 手动推送 -->
      <el-card header="手动推送测试" class="manual-push" style="margin-top: 20px;">
        <el-form :model="manualPush" label-width="100px">
          <el-form-item label="推送类型">
            <el-select v-model="manualPush.type" placeholder="选择推送类型">
              <el-option label="观察信号" value="observe" />
              <el-option label="再平衡信号" value="rebalance" />
              <el-option label="风控信号" value="risk" />
            </el-select>
          </el-form-item>
          <el-form-item label="推送内容">
            <el-input
              v-model="manualPush.content"
              type="textarea"
              :rows="3"
              placeholder="请输入推送内容"
            />
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="sendManualPush">发送测试推送</el-button>
          </el-form-item>
        </el-form>
      </el-card>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'

// 推送服务状态
const pushServiceStatus = ref(true)
const lastPushTime = ref('2024-01-15 15:30:00')
const todayPushCount = ref(3)

// 推送配置
const pushConfig = ref({
  pushTime: '15:30',
  pushLevel: 'important'
})

// 推送历史
const pushHistory = ref([
  {
    time: '2024-01-15 15:30:00',
    type: '再平衡信号',
    content: '检测到510330.XSHG权重突破容忍区间，建议执行阈值再平衡',
    status: '已发送'
  },
  {
    time: '2024-01-15 09:30:00', 
    type: '观察信号',
    content: '所有资产权重均在容忍区间内，无需操作',
    status: '已发送'
  },
  {
    time: '2024-01-14 15:30:00',
    type: '风控信号',
    content: '组合整体回撤达到15%，触发黄色预警',
    status: '发送失败'
  }
])

// 手动推送
const manualPush = ref({
  type: '',
  content: ''
})

// 方法
const togglePushService = () => {
  pushServiceStatus.value = !pushServiceStatus.value
  ElMessage.success(`推送服务${pushServiceStatus.value ? '已启动' : '已停止'}`)
}

const savePushConfig = () => {
  ElMessage.success('推送配置已保存')
}

const getSignalTypeTag = (type: string) => {
  const typeMap: Record<string, string> = {
    '观察信号': 'info',
    '再平衡信号': 'warning', 
    '风控信号': 'danger'
  }
  return typeMap[type] || 'info'
}

const resendPush = (row: any) => {
  row.status = '已发送'
  ElMessage.success('推送已重发')
}

const sendManualPush = () => {
  if (!manualPush.value.type || !manualPush.value.content) {
    ElMessage.warning('请选择推送类型并输入内容')
    return
  }
  
  const typeMap: Record<string, string> = {
    'observe': '观察信号',
    'rebalance': '再平衡信号', 
    'risk': '风控信号'
  }
  
  pushHistory.value.unshift({
    time: new Date().toLocaleString(),
    type: typeMap[manualPush.value.type],
    content: manualPush.value.content,
    status: '已发送'
  })
  
  ElMessage.success('测试推送已发送')
  manualPush.value = { type: '', content: '' }
}

onMounted(() => {
  console.log('微信推送服务页面已加载')
})
</script>

<style scoped>
.wechat-push-container {
  padding: 20px;
}

.push-service-card {
  min-height: 600px;
}

.status-content {
  text-align: center;
}

.status-info {
  margin-top: 15px;
}

.status-info p {
  margin: 5px 0;
  color: #666;
}
</style>