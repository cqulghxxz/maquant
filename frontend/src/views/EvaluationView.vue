<template>
  <div class="evaluation-container">
    <el-card header="定期评估与系统维护" class="evaluation-card">
      <!-- 评估概览 -->
      <el-row :gutter="20" class="evaluation-overview">
        <el-col :span="8">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #1890ff; font-weight: bold;">评估周期</span>
            </template>
            <div class="cycle-content">
              <div class="cycle-item">
                <h4>月度检查</h4>
                <p><strong>下次检查：</strong>{{ nextMonthlyCheck }}</p>
                <p><strong>状态：</strong>
                  <el-tag :type="monthlyCheckStatus ? 'success' : 'warning'" size="small">
                    {{ monthlyCheckStatus ? '已完成' : '待检查' }}
                  </el-tag>
                </p>
                <el-button 
                  type="primary" 
                  size="small" 
                  @click="performMonthlyCheck"
                  style="margin-top: 10px;"
                >
                  执行月度检查
                </el-button>
              </div>
              
              <div class="cycle-item" style="margin-top: 20px;">
                <h4>年度评估</h4>
                <p><strong>下次评估：</strong>{{ nextAnnualEvaluation }}</p>
                <p><strong>状态：</strong>
                  <el-tag :type="annualEvaluationStatus ? 'success' : 'warning'" size="small">
                    {{ annualEvaluationStatus ? '已完成' : '待评估' }}
                  </el-tag>
                </p>
                <el-button 
                  type="primary" 
                  size="small" 
                  @click="performAnnualEvaluation"
                  style="margin-top: 10px;"
                >
                  开始年度评估
                </el-button>
              </div>
            </div>
          </el-card>
        </el-col>
        
        <el-col :span="16">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #1890ff; font-weight: bold;">系统健康状态</span>
            </template>
            <el-table :data="systemHealth" style="width: 100%">
              <el-table-column prop="component" label="组件" width="150" />
              <el-table-column prop="status" label="状态" width="100">
                <template #default="{ row }">
                  <el-tag :type="getHealthTagType(row.status)" size="small">
                    {{ row.status }}
                  </el-tag>
                </template>
              </el-table-column>
              <el-table-column prop="lastCheck" label="最后检查" width="120" />
              <el-table-column prop="details" label="详情" />
              <el-table-column label="操作" width="100">
                <template #default="{ row }">
                  <el-button size="small" @click="checkComponent(row)">检查</el-button>
                </template>
              </el-table-column>
            </el-table>
          </el-card>
        </el-col>
      </el-row>

      <!-- 月度检查内容 -->
      <el-card header="月度检查内容" class="monthly-check" style="margin-top: 20px;">
        <el-checkbox-group v-model="monthlyCheckItems">
          <el-row :gutter="20">
            <el-col :span="12">
              <el-checkbox label="泡沫止盈阀条件核查" value="bubbleValve" />
              <div class="check-detail" v-if="monthlyCheckItems.includes('bubbleValve')">
                <p><strong>检查内容：</strong></p>
                <ul>
                  <li>涨幅 > 80%（自上次年度再平衡）</li>
                  <li>PE-TTM分位数 > 历史90%</li>
                </ul>
              </div>
            </el-col>
            <el-col :span="12">
              <el-checkbox label="数据源稳定性检查" value="dataSource" />
              <div class="check-detail" v-if="monthlyCheckItems.includes('dataSource')">
                <p><strong>检查内容：</strong></p>
                <ul>
                  <li>Wind数据接口状态</li>
                  <li>实时行情数据准确性</li>
                  <li>历史数据完整性</li>
                </ul>
              </div>
            </el-col>
          </el-row>
          
          <el-row :gutter="20" style="margin-top: 15px;">
            <el-col :span="12">
              <el-checkbox label="微信推送服务检查" value="wechatPush" />
              <div class="check-detail" v-if="monthlyCheckItems.includes('wechatPush')">
                <p><strong>检查内容：</strong></p>
                <ul>
                  <li>推送服务运行状态</li>
                  <li>消息送达率统计</li>
                  <li>推送延迟情况</li>
                </ul>
              </div>
            </el-col>
            <el-col :span="12">
              <el-checkbox label="系统日志分析" value="systemLogs" />
              <div class="check-detail" v-if="monthlyCheckItems.includes('systemLogs')">
                <p><strong>检查内容：</strong></p>
                <ul>
                  <li>错误日志分析</li>
                  <li>性能瓶颈识别</li>
                  <li>安全事件排查</li>
                </ul>
              </div>
            </el-col>
          </el-row>
        </el-checkbox-group>
        
        <div class="check-actions" style="margin-top: 20px; text-align: center;">
          <el-button type="primary" @click="saveMonthlyCheck">保存检查结果</el-button>
          <el-button @click="generateMonthlyReport">生成月度报告</el-button>
        </div>
      </el-card>

      <!-- 年度评估内容 -->
      <el-card header="年度评估内容" class="annual-evaluation" style="margin-top: 20px;">
        <el-steps :active="annualEvaluationStep" align-center>
          <el-step title="资产标的审视" description="审查ETF规模、跟踪误差等" />
          <el-step title="宏观逻辑评估" description="评估投资逻辑是否成立" />
          <el-step title="个人情况审查" description="收入、健康状况等影响评估" />
          <el-step title="规则执行复盘" description="检查全年风控触发情况" />
          <el-step title="附属策略审查" description="评估网格策略等有效性" />
          <el-step title="系统维护校准" description="数据源一致性检查" />
        </el-steps>
        
        <div class="evaluation-content" style="margin-top: 30px;">
          <div v-if="annualEvaluationStep === 1">
            <h4>第一步：资产标的审视</h4>
            <el-table :data="etfReview" style="width: 100%; margin-top: 15px;">
              <el-table-column prop="code" label="ETF代码" width="120" />
              <el-table-column prop="name" label="名称" width="150" />
              <el-table-column prop="scale" label="规模(亿元)" />
              <el-table-column prop="trackingError" label="跟踪误差" />
              <el-table-column prop="manager" label="基金经理" />
              <el-table-column label="评估结果" width="100">
                <template #default="{ row }">
                  <el-tag :type="row.reviewResult === '通过' ? 'success' : 'warning'" size="small">
                    {{ row.reviewResult }}
                  </el-tag>
                </template>
              </el-table-column>
            </el-table>
          </div>
          
          <div v-if="annualEvaluationStep === 2">
            <h4>第二步：宏观逻辑评估</h4>
            <el-form :model="macroReview" label-width="120px" style="margin-top: 15px;">
              <el-form-item label="核心逻辑是否成立">
                <el-radio-group v-model="macroReview.coreLogic">
                  <el-radio value="成立">成立</el-radio>
                  <el-radio value="需调整">需调整</el-radio>
                  <el-radio value="不成立">不成立</el-radio>
                </el-radio-group>
              </el-form-item>
              <el-form-item label="调整建议">
                <el-input 
                  v-model="macroReview.suggestion" 
                  type="textarea" 
                  :rows="3" 
                  placeholder="如有调整建议请详细说明"
                />
              </el-form-item>
            </el-form>
          </div>
          
          <div class="evaluation-actions" style="margin-top: 30px; text-align: center;">
            <el-button 
              v-if="annualEvaluationStep > 1" 
              @click="annualEvaluationStep--"
            >
              上一步
            </el-button>
            <el-button 
              type="primary" 
              @click="nextEvaluationStep"
              :disabled="annualEvaluationStep === 6"
            >
              {{ annualEvaluationStep === 6 ? '完成评估' : '下一步' }}
            </el-button>
          </div>
        </div>
      </el-card>

      <!-- 系统失效预案 -->
      <el-card header="系统失效预案" class="failure-plan" style="margin-top: 20px;">
        <el-alert
          title="重要：系统失效时的备用方案"
          type="warning"
          description="若MAQuant及微信推送服务因技术原因长期无法使用，应立即启用备用方案"
          show-icon
          :closable="false"
        />
        
        <div class="plan-content" style="margin-top: 15px;">
          <h4>备用方案执行流程：</h4>
          <ol>
            <li>在Excel中手动实现【再平衡核心算法】</li>
            <li>所有计算由两人复核确认</li>
            <li>使用标准化计算模板</li>
            <li>严格按照手册规定执行操作</li>
          </ol>
          
          <div class="plan-actions" style="margin-top: 20px;">
            <el-button type="warning" @click="downloadTemplate">
              <el-icon><Download /></el-icon>
              下载标准化模板
            </el-button>
            <el-button @click="viewFailurePlan">查看完整预案</el-button>
          </div>
        </div>
      </el-card>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

// 评估概览
const nextMonthlyCheck = ref('2024-02-01')
const monthlyCheckStatus = ref(false)
const nextAnnualEvaluation = ref('2024-12-30')
const annualEvaluationStatus = ref(false)

// 系统健康状态
const systemHealth = ref([
  {
    component: '数据接口',
    status: '正常',
    lastCheck: '2024-01-15',
    details: 'Wind数据接口连接稳定'
  },
  {
    component: '微信推送',
    status: '正常', 
    lastCheck: '2024-01-15',
    details: '推送服务运行正常，今日推送3次'
  },
  {
    component: '计算引擎',
    status: '正常',
    lastCheck: '2024-01-15',
    details: '再平衡算法计算准确'
  },
  {
    component: '数据库',
    status: '需维护',
    lastCheck: '2024-01-10',
    details: '建议进行数据备份'
  }
])

// 月度检查
const monthlyCheckItems = ref([])

// 年度评估
const annualEvaluationStep = ref(1)
const etfReview = ref([
  { code: '510330.XSHG', name: '沪深300ETF', scale: '800', trackingError: '0.05%', manager: '张三', reviewResult: '通过' },
  { code: '159915.XSHE', name: '创业板ETF', scale: '350', trackingError: '0.08%', manager: '李四', reviewResult: '通过' },
  { code: '510500.XSHG', name: '中证500ETF', scale: '280', trackingError: '0.06%', manager: '王五', reviewResult: '通过' },
  { code: '513100.XSHG', name: '纳指ETF', scale: '150', trackingError: '0.12%', manager: '赵六', reviewResult: '需关注' },
  { code: '159920.XSHE', name: '恒生ETF', scale: '90', trackingError: '0.09%', manager: '钱七', reviewResult: '通过' }
])

const macroReview = ref({
  coreLogic: '成立',
  suggestion: ''
})

// 方法
const getHealthTagType = (status: string) => {
  const typeMap: Record<string, string> = {
    '正常': 'success',
    '需维护': 'warning',
    '异常': 'danger',
    '离线': 'info'
  }
  return typeMap[status] || 'info'
}

const performMonthlyCheck = () => {
  monthlyCheckStatus.value = true
  ElMessage.success('月度检查已完成')
}

const performAnnualEvaluation = () => {
  annualEvaluationStatus.value = true
  annualEvaluationStep.value = 1
  ElMessage.success('年度评估已开始')
}

const checkComponent = (row: any) => {
  row.lastCheck = new Date().toISOString().split('T')[0]
  row.status = '正常'
  ElMessage.success(`${row.component}检查完成`)
}

const saveMonthlyCheck = () => {
  if (monthlyCheckItems.value.length === 0) {
    ElMessage.warning('请选择要检查的项目')
    return
  }
  ElMessage.success('月度检查结果已保存')
}

const generateMonthlyReport = () => {
  ElMessage.info('月度报告生成中...')
}

const nextEvaluationStep = () => {
  if (annualEvaluationStep.value < 6) {
    annualEvaluationStep.value++
  } else {
    ElMessage.success('年度评估已完成')
  }
}

const downloadTemplate = () => {
  ElMessage.info('开始下载标准化模板...')
}

const viewFailurePlan = () => {
  ElMessageBox.alert(
    '系统失效完整预案：\n\n' +
    '1. 立即启用Excel标准化计算模板\n' +
    '2. 手动输入持仓数据和市场数据\n' +
    '3. 使用再平衡核心算法进行计算\n' +
    '4. 所有计算结果由两人复核\n' +
    '5. 严格按照手册规定执行操作\n' +
    '6. 记录所有手动操作过程',
    '系统失效预案'
  )
}

onMounted(() => {
  console.log('定期评估页面已加载')
})
</script>

<style scoped>
.evaluation-container {
  padding: 20px;
}

.evaluation-card {
  min-height: 600px;
}

.cycle-content {
  text-align: center;
}

.cycle-item {
  padding: 15px;
  border: 1px solid #e6e6e6;
  border-radius: 4px;
  margin-bottom: 15px;
}

.cycle-item h4 {
  margin: 0 0 10px 0;
  color: #333;
}

.cycle-item p {
  margin: 5px 0;
  color: #666;
}

.check-detail {
  background: #f8f9fa;
  padding: 10px;
  border-radius: 4px;
  margin-top: 10px;
}

.check-detail ul {
  margin: 5px 0;
  padding-left: 20px;
}

.check-detail li {
  margin: 3px 0;
  color: #666;
}

.check-actions {
  text-align: center;
}

.evaluation-content h4 {
  color: #333;
  margin-bottom: 15px;
}

.evaluation-actions {
  text-align: center;
}

.plan-content ol {
  margin: 10px 0;
  padding-left: 20px;
}

.plan-content li {
  margin: 8px 0;
  color: #666;
}

.plan-actions {
  text-align: center;
}
</style>