<template>
  <div class="operation-container">
    <el-card header="操作执行与反馈" class="operation-card">
      <!-- 当前操作清单 -->
      <el-card header="当前操作清单" class="current-operation" v-if="currentOperation">
        <el-alert
          :title="`${currentOperation.type} - ${currentOperation.title}`"
          :type="getOperationAlertType(currentOperation.type) === 'danger' ? 'error' : getOperationAlertType(currentOperation.type)"
          :description="currentOperation.description"
          show-icon
          :closable="false"
        />
        
        <el-divider />
        
        <div class="operation-details">
          <el-row :gutter="20">
            <el-col :span="12">
              <h4>📋 操作清单</h4>
              <el-table :data="currentOperation.actions" size="small" style="margin-top: 10px;">
                <el-table-column prop="etfCode" label="ETF代码" width="100" />
                <el-table-column prop="action" label="操作" width="80">
                  <template #default="{ row }">
                    <el-tag :type="row.action === '买入' ? 'success' : 'danger'" size="small">
                      {{ row.action }}
                    </el-tag>
                  </template>
                </el-table-column>
                <el-table-column prop="amount" label="金额(元)" />
                <el-table-column prop="referencePrice" label="参考价" />
              </el-table>
            </el-col>
            
            <el-col :span="12">
              <h4>⏰ 执行窗口</h4>
              <div class="execution-window">
                <p><strong>推荐执行时段：</strong></p>
                <ul>
                  <li>上午 10:30 - 11:00</li>
                  <li>下午 14:00 - 14:30</li>
                </ul>
                <p><strong>限价单规则：</strong>参考价 ± 0.5%</p>
                <p><strong>备用方案：</strong>若当日无法成交，连续3个交易日持续挂单</p>
              </div>
              
              <div class="action-buttons" style="margin-top: 20px;">
                <el-button type="primary" size="large" @click="startExecution">
                  <el-icon><Check /></el-icon>
                  开始执行
                </el-button>
                <el-button type="warning" size="large" @click="reviewOperation">
                  <el-icon><View /></el-icon>
                  详细复核
                </el-button>
              </div>
            </el-col>
          </el-row>
        </div>
      </el-card>

      <!-- 无操作清单时的提示 -->
      <el-result
        v-else
        icon="info"
        title="暂无待执行操作"
        sub-title="系统将在检测到需要操作时自动生成操作清单"
      >
        <template #extra>
          <el-button type="primary" @click="refreshOperations">刷新状态</el-button>
        </template>
      </el-result>

      <!-- 信号等级与冲突处理 -->
      <el-card header="信号等级与冲突处理" class="signal-management" style="margin-top: 20px;">
        <el-tabs v-model="activeSignalTab">
          <el-tab-pane label="信号等级管理" name="levels">
            <div class="signal-content">
              <el-descriptions title="信号等级定义" :column="2" border>
                <el-descriptions-item label="L1级信号">观察信号 - 权重在容忍区间内，无需操作</el-descriptions-item>
                <el-descriptions-item label="L2级信号">再平衡信号 - 触发阈值再平衡或季度/年度再平衡</el-descriptions-item>
                <el-descriptions-item label="L3级信号">风控信号 - 触发回撤预警或安全阀条件</el-descriptions-item>
                <el-descriptions-item label="L4级信号">紧急信号 - 需要立即处理的重大风险</el-descriptions-item>
              </el-descriptions>
              <div style="margin-top: 20px;">
                <h4>优先级规则</h4>
                <p>L4 > L3 > L2 > L1，高级别信号优先执行，低级别信号暂停或取消。</p>
              </div>
            </div>
          </el-tab-pane>
          
          <el-tab-pane label="冲突处理机制" name="conflicts">
            <div class="conflict-content">
              <h4>主系统信号与附属策略冲突处理</h4>
              <el-descriptions :column="1" border>
                <el-descriptions-item label="L2或更高级别信号">
                  所有附属策略必须立即终止并将资产合并回主组合
                </el-descriptions-item>
                <el-descriptions-item label="L1级信号">
                  附属策略可以继续运行，但需监控主系统信号变化
                </el-descriptions-item>
              </el-descriptions>
              <div style="margin-top: 20px;">
                <h4>多信号同时触发处理</h4>
                <p>当多个不同级别的信号同时触发时，执行最高级别信号，其他信号记录但不执行。</p>
              </div>
            </div>
          </el-tab-pane>
        </el-tabs>
      </el-card>

      <!-- 执行反馈 -->
      <el-card header="执行反馈记录" class="feedback-record" style="margin-top: 20px;">
        <el-table :data="feedbackRecords" style="width: 100%">
          <el-table-column prop="date" label="执行日期" width="120" />
          <el-table-column prop="type" label="操作类型" width="100">
            <template #default="{ row }">
              <el-tag :type="getOperationAlertType(row.type)" size="small">
                {{ row.type }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="status" label="执行状态" width="100">
            <template #default="{ row }">
              <el-tag :type="row.status === '已完成' ? 'success' : 'warning'" size="small">
                {{ row.status }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="actions" label="操作内容" />
          <el-table-column prop="feedback" label="反馈说明" />
          <el-table-column label="操作" width="120">
            <template #default="{ row }">
              <el-button size="small" @click="viewFeedbackDetail(row)">查看详情</el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-card>

      <!-- 手动记录反馈 -->
      <el-card header="手动记录反馈" class="manual-feedback" style="margin-top: 20px;">
        <el-form :model="manualFeedback" label-width="100px">
          <el-form-item label="操作类型">
            <el-select v-model="manualFeedback.type" placeholder="选择操作类型">
              <el-option label="阈值再平衡" value="threshold" />
              <el-option label="季度定投" value="quarterly" />
              <el-option label="年度再平衡" value="annual" />
              <el-option label="风控操作" value="risk" />
            </el-select>
          </el-form-item>
          <el-form-item label="执行日期">
            <el-date-picker
              v-model="manualFeedback.date"
              type="date"
              placeholder="选择执行日期"
            />
          </el-form-item>
          <el-form-item label="操作内容">
            <el-input
              v-model="manualFeedback.actions"
              type="textarea"
              :rows="2"
              placeholder="描述具体操作内容"
            />
          </el-form-item>
          <el-form-item label="反馈说明">
            <el-input
              v-model="manualFeedback.feedback"
              type="textarea"
              :rows="3"
              placeholder="记录执行情况、遇到的问题等"
            />
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="submitManualFeedback">提交反馈</el-button>
          </el-form-item>
        </el-form>
      </el-card>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

// 信号等级与冲突处理相关数据
const activeSignalTab = ref('levels')

// 当前操作清单
const currentOperation = ref({
  id: 'OP20240115001',
  type: '阈值再平衡',
  title: '资产权重突破容忍区间',
  description: '检测到510330.XSHG权重突破容忍区间，建议立即执行阈值再平衡操作',
  triggerTime: '2024-01-15 15:30:00',
  actions: [
    { etfCode: '510330.XSHG', action: '卖出', amount: 12500, referencePrice: 3.85 },
    { etfCode: '159915.XSHE', action: '买入', amount: 8500, referencePrice: 2.12 },
    { etfCode: '513100.XSHG', action: '买入', amount: 4000, referencePrice: 1.45 }
  ]
})

// 执行反馈记录
const feedbackRecords = ref([
  {
    date: '2024-01-10',
    type: '季度定投',
    status: '已完成',
    actions: '买入510330(2500元), 159915(1500元), 510500(1500元), 513100(1000元), 159920(1000元)',
    feedback: '全部成交，执行顺利'
  },
  {
    date: '2024-01-05', 
    type: '阈值再平衡',
    status: '部分完成',
    actions: '卖出513100(8000元), 买入510330(6000元)',
    feedback: '513100因涨跌停未成交，已连续挂单3日'
  },
  {
    date: '2023-12-30',
    type: '年度再平衡',
    status: '已完成', 
    actions: '全面调整至目标权重，合并第一季度定投',
    feedback: '执行完成，组合已复位至目标配置'
  }
])

// 手动反馈
const manualFeedback = ref({
  type: '',
  date: '',
  actions: '',
  feedback: ''
})

// 方法
const getOperationAlertType = (type: string) => {
  const typeMap: Record<string, string> = {
    '阈值再平衡': 'danger',
    '季度定投': 'warning',
    '年度再平衡': 'info',
    '风控操作': 'danger'
  }
  return typeMap[type] || 'info'
}

const startExecution = async () => {
  try {
    await ElMessageBox.confirm(
      '确认开始执行当前操作清单？请确保已复核操作逻辑。',
      '确认执行',
      {
        confirmButtonText: '确认执行',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    
    ElMessage.success('操作执行已开始，请在交易时段完成交易')
    
    // 模拟执行过程
    setTimeout(() => {
      feedbackRecords.value.unshift({
        date: new Date().toISOString().split('T')[0],
        type: currentOperation.value.type,
        status: '执行中',
        actions: currentOperation.value.actions.map(a => 
          `${a.etfCode}${a.action}${a.amount}元`
        ).join(', '),
        feedback: '正在执行中...'
      })
    }, 1000)
    
  } catch (error) {
    ElMessage.info('操作已取消')
  }
}

const reviewOperation = () => {
  ElMessageBox.alert(
    `操作触发逻辑：${currentOperation.value.description}\n\n` +
    '请复核：\n' +
    '1. 权重偏离是否确实突破容忍区间\n' + 
    '2. 操作金额计算是否正确\n' +
    '3. 参考价格是否合理',
    '操作复核'
  )
}

const refreshOperations = () => {
  ElMessage.info('已刷新操作状态')
}

const viewFeedbackDetail = (row: any) => {
  ElMessageBox.alert(
    `执行详情：\n` +
    `日期：${row.date}\n` +
    `类型：${row.type}\n` +
    `状态：${row.status}\n` +
    `操作：${row.actions}\n` +
    `反馈：${row.feedback}`,
    '执行反馈详情'
  )
}

const submitManualFeedback = () => {
  if (!manualFeedback.value.type || !manualFeedback.value.date || 
      !manualFeedback.value.actions) {
    ElMessage.warning('请填写完整的反馈信息')
    return
  }
  
  const typeMap: Record<string, string> = {
    'threshold': '阈值再平衡',
    'quarterly': '季度定投', 
    'annual': '年度再平衡',
    'risk': '风控操作'
  }
  
  feedbackRecords.value.unshift({
    date: manualFeedback.value.date,
    type: typeMap[manualFeedback.value.type] || manualFeedback.value.type,
    status: '已完成',
    actions: manualFeedback.value.actions,
    feedback: manualFeedback.value.feedback || '手动记录'
  })
  
  ElMessage.success('反馈记录已提交')
  manualFeedback.value = { type: '', date: '', actions: '', feedback: '' }
}

onMounted(() => {
  console.log('操作执行与反馈页面已加载')
})
</script>

<style scoped>
.operation-container {
  padding: 20px;
}

.operation-card {
  min-height: 600px;
}

.operation-details h4 {
  margin-bottom: 10px;
  color: #333;
}

.execution-window {
  background: #f8f9fa;
  padding: 15px;
  border-radius: 4px;
}

.execution-window ul {
  margin: 10px 0;
  padding-left: 20px;
}

.execution-window li {
  margin: 5px 0;
}

.action-buttons {
  text-align: center;
}
</style>