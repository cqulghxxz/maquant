<template>
  <div class="emergency-fund-container">
    <el-card header="生活应急资金管理条例" class="emergency-fund-card">
      <!-- 核心原则提醒 -->
      <el-alert
        title="核心原则：投资组合有效执行的前提是生活应急资金已足额建立"
        type="warning"
        description="在向'进取型传子组合'投入首笔初始资金前，必须优先足额建立此应急资金。"
        show-icon
        :closable="false"
        style="margin-bottom: 20px;"
      />
      
      <!-- 应急资金概览 -->
      <el-row :gutter="20" class="fund-overview">
        <el-col :span="8">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #1890ff; font-weight: bold;">资金状态</span>
            </template>
            <div class="fund-status">
              <div class="status-item">
                <span class="status-label">当前余额</span>
                <span class="status-value">¥{{ formatAmount(currentBalance) }}</span>
              </div>
              <div class="status-item">
                <span class="status-label">目标额度</span>
                <span class="status-value">¥{{ formatAmount(targetAmount) }}</span>
              </div>
              <div class="status-item">
                <span class="status-label">充足率</span>
                <span class="status-value">{{ adequacyRate }}%</span>
                <el-progress 
                  :percentage="adequacyRate" 
                  :status="getAdequacyStatus(adequacyRate)"
                  style="margin-top: 5px;"
                />
              </div>
            </div>
          </el-card>
        </el-col>
        
        <el-col :span="8">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #1890ff; font-weight: bold;">月度支出</span>
            </template>
            <div class="expense-status">
              <div class="expense-item">
                <span class="expense-label">月度必要支出</span>
                <span class="expense-value">¥{{ formatAmount(monthlyExpense) }}</span>
              </div>
              <div class="expense-item">
                <span class="expense-label">覆盖月数</span>
                <span class="expense-value">{{ coverageMonths }} 个月</span>
              </div>
              <div class="expense-item">
                <span class="expense-label">评估时间</span>
                <span class="expense-value">{{ lastAssessment }}</span>
              </div>
            </div>
          </el-card>
        </el-col>
        
        <el-col :span="8">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #1890ff; font-weight: bold;">资金存放</span>
            </template>
            <div class="storage-status">
              <div class="storage-item">
                <span class="storage-label">主要存放</span>
                <span class="storage-value">银行活期存款</span>
              </div>
              <div class="storage-item">
                <span class="storage-label">次要存放</span>
                <span class="storage-value">货币基金</span>
              </div>
              <div class="storage-item">
                <span class="storage-label">账户状态</span>
                <el-tag :type="accountStatus ? 'success' : 'warning'" size="small">
                  {{ accountStatus ? '正常' : '需检查' }}
                </el-tag>
              </div>
            </div>
          </el-card>
        </el-col>
      </el-row>

      <!-- 资金动用审批流程 -->
      <el-card header="资金动用审批流程" class="approval-process" style="margin-top: 20px;">
        <el-steps :active="approvalStep" align-center>
          <el-step title="申请" description="填写动用申请说明书" />
          <el-step title="审批" description="严格审批动用必要性" />
          <el-step title="执行" description="通过MAQuant系统执行" />
          <el-step title="记录" description="归档动用记录文件" />
          <el-step title="补充" description="制定资金补充计划" />
        </el-steps>
        
        <div class="approval-actions" style="margin-top: 20px; text-align: center;">
          <el-button type="primary" @click="startApprovalProcess" v-if="approvalStep === 0">
            <el-icon><DocumentAdd /></el-icon>
            开始动用申请
          </el-button>
          <el-button type="warning" @click="viewApprovalHistory" v-else>
            <el-icon><Document /></el-icon>
            查看审批历史
          </el-button>
        </div>
      </el-card>

      <!-- 资金补充计划 -->
      <el-card header="资金补充计划" class="replenishment-plan" style="margin-top: 20px;">
        <el-form :model="replenishmentForm" label-width="120px">
          <el-form-item label="补充目标">
            <el-input-number 
              v-model="replenishmentForm.targetAmount" 
              :min="currentBalance" 
              :max="targetAmount"
              :step="1000"
              style="width: 200px;"
            />
            <span style="margin-left: 10px;">元</span>
          </el-form-item>
          
          <el-form-item label="补充期限">
            <el-select v-model="replenishmentForm.duration" placeholder="选择补充期限">
              <el-option label="3个月内" value="3" />
              <el-option label="6个月内" value="6" />
              <el-option label="12个月内" value="12" />
            </el-select>
          </el-form-item>
          
          <el-form-item label="补充方式">
            <el-radio-group v-model="replenishmentForm.method">
              <el-radio value="月度收入提取">月度收入提取</el-radio>
              <el-radio value="季度收入提取">季度收入提取</el-radio>
              <el-radio value="其他资金来源">其他资金来源</el-radio>
            </el-radio-group>
          </el-form-item>
          
          <el-form-item>
            <el-button type="primary" @click="saveReplenishmentPlan">保存补充计划</el-button>
            <el-button @click="resetReplenishmentForm">重置</el-button>
          </el-form-item>
        </el-form>
      </el-card>

      <!-- 年度评估提醒 -->
      <el-card header="年度评估提醒" class="annual-assessment" style="margin-top: 20px;">
        <el-alert
          :title="`下次年度评估：${nextAssessmentDate}`"
          type="info"
          description="每年进行年度财务评估时，需根据家庭支出情况重新核定'必要总支出'，并相应调整应急资金的目标额度。"
          show-icon
          :closable="false"
        />
        
        <div class="assessment-actions" style="margin-top: 15px; text-align: center;">
          <el-button type="warning" @click="startAnnualAssessment">
            <el-icon><Calendar /></el-icon>
            开始年度评估
          </el-button>
          <el-button type="info" @click="viewAssessmentHistory">
            <el-icon><Histogram /></el-icon>
            查看评估历史
          </el-button>
        </div>
      </el-card>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

// 应急资金数据
const currentBalance = ref(150000)
const targetAmount = ref(180000)
const monthlyExpense = ref(15000)
const lastAssessment = ref('2024-12-30')
const accountStatus = ref(true)

// 审批流程状态
const approvalStep = ref(0)

// 资金补充计划表单
const replenishmentForm = ref({
  targetAmount: 180000,
  duration: '6',
  method: '月度收入提取'
})

// 计算属性
const adequacyRate = computed(() => {
  return Math.round((currentBalance.value / targetAmount.value) * 100)
})

const coverageMonths = computed(() => {
  return Math.floor(currentBalance.value / monthlyExpense.value)
})

const nextAssessmentDate = computed(() => {
  const lastDate = new Date(lastAssessment.value)
  const nextDate = new Date(lastDate.getFullYear() + 1, lastDate.getMonth(), lastDate.getDate())
  return nextDate.toISOString().split('T')[0]
})

// 方法
const formatAmount = (amount: number) => {
  return amount.toLocaleString('zh-CN')
}

const getAdequacyStatus = (rate: number) => {
  if (rate >= 100) return 'success'
  if (rate >= 80) return 'warning'
  return 'exception'
}

const startApprovalProcess = async () => {
  try {
    await ElMessageBox.confirm(
      '确认开始生活应急资金动用申请流程？此流程需要严格审批。',
      '确认开始申请',
      {
        confirmButtonText: '确认开始',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    
    approvalStep.value = 1
    ElMessage.success('动用申请流程已开始')
    
  } catch (error) {
    ElMessage.info('申请已取消')
  }
}

const viewApprovalHistory = () => {
  ElMessage.info('查看审批历史功能开发中...')
}

const saveReplenishmentPlan = () => {
  ElMessage.success('资金补充计划已保存')
}

const resetReplenishmentForm = () => {
  replenishmentForm.value = {
    targetAmount: targetAmount.value,
    duration: '6',
    method: '月度收入提取'
  }
}

const startAnnualAssessment = () => {
  ElMessage.info('年度评估功能开发中...')
}

const viewAssessmentHistory = () => {
  ElMessage.info('查看评估历史功能开发中...')
}

onMounted(() => {
  console.log('生活应急资金管理页面已加载')
})
</script>

<style scoped>
.emergency-fund-container {
  padding: 20px;
}

.emergency-fund-card {
  min-height: 600px;
}

.fund-status .status-item,
.expense-status .expense-item,
.storage-status .storage-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin: 10px 0;
  padding: 8px 0;
  border-bottom: 1px solid #f0f0f0;
}

.status-label,
.expense-label,
.storage-label {
  color: #666;
  font-size: 14px;
}

.status-value,
.expense-value,
.storage-value {
  color: #333;
  font-weight: bold;
  font-size: 16px;
}

.approval-actions,
.assessment-actions {
  text-align: center;
}

.replenishment-plan {
  margin-top: 20px;
}

.annual-assessment {
  margin-top: 20px;
}
</style>