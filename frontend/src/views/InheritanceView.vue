<template>
  <div class="inheritance-container">
    <el-card header="资产传承与过户执行预案" class="inheritance-card">
      <!-- 核心原则提醒 -->
      <el-alert
        title="核心原则：生前规划，避免身后与失能混乱"
        type="warning"
        description="所有安排必须以符合《民法典》等法律法规为最高前提。请立即执行本页面的所有关键行动项。"
        show-icon
        :closable="false"
        style="margin-bottom: 20px;"
      />

      <!-- 关键法律工具配置 -->
      <el-card header="关键法律工具与设置" class="legal-tools">
        <el-table :data="legalTools" style="width: 100%">
          <el-table-column prop="tool" label="法律工具" width="150" />
          <el-table-column prop="purpose" label="功能与目的" />
          <el-table-column prop="status" label="配置状态" width="100">
            <template #default="{ row }">
              <el-tag :type="getStatusTagType(row.status)" size="small">
                {{ row.status }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="deadline" label="完成期限" width="120" />
          <el-table-column label="操作" width="150">
            <template #default="{ row }">
              <el-button 
                size="small" 
                :type="row.status === '未完成' ? 'primary' : 'success'"
                @click="configureTool(row)"
              >
                {{ row.status === '未完成' ? '立即配置' : '查看详情' }}
              </el-button>
            </template>
          </el-table-column>
        </el-table>
        
        <div class="tool-reminder" style="margin-top: 15px; padding: 10px; background: #f0f9ff; border-radius: 4px;">
          <p><strong>⚠️ 重要提醒：</strong>请立即执行上述所有法律工具的配置，这是确保资产顺利传承的关键步骤。</p>
        </div>
      </el-card>

      <!-- 证券账户指定交易配置 -->
      <el-card header="证券账户指定交易配置" class="account-designation" style="margin-top: 20px;">
        <el-alert
          title="这是最核心、最快捷的资产传承步骤"
          type="info"
          description="通过券商提供的指定交易功能，确保资产在身后无需通过复杂的遗产认证程序，直接过户给指定受益人。"
          show-icon
          :closable="false"
        />
        
        <div class="designation-content" style="margin-top: 15px;">
          <el-form :model="accountDesignation" label-width="120px">
            <el-form-item label="券商名称">
              <el-input v-model="accountDesignation.broker" placeholder="请输入券商名称" />
            </el-form-item>
            <el-form-item label="证券账户">
              <el-input v-model="accountDesignation.account" placeholder="请输入证券账户号码" />
            </el-form-item>
            <el-form-item label="指定交易功能">
              <el-radio-group v-model="accountDesignation.designationAvailable">
                <el-radio value="available">可用</el-radio>
                <el-radio value="unavailable">不可用</el-radio>
                <el-radio value="unknown">待核实</el-radio>
              </el-radio-group>
            </el-form-item>
            
            <div v-if="accountDesignation.designationAvailable === 'available'" style="margin-top: 20px;">
              <h4>受益人配置</h4>
              <el-table :data="beneficiaries" style="width: 100%">
                <el-table-column prop="name" label="受益人姓名" />
                <el-table-column prop="relationship" label="关系" />
                <el-table-column prop="idCard" label="身份证号" />
                <el-table-column prop="percentage" label="分配比例" />
                <el-table-column label="操作" width="100">
                  <template #default="{ row }">
                    <el-button size="small" @click="editBeneficiary(row)">编辑</el-button>
                  </template>
                </el-table-column>
              </el-table>
              
              <div style="margin-top: 15px;">
                <el-button type="primary" @click="addBeneficiary">添加受益人</el-button>
                <el-button @click="saveDesignation">保存配置</el-button>
              </div>
            </div>
            
            <div v-else-if="accountDesignation.designationAvailable === 'unavailable'" style="margin-top: 20px;">
              <el-alert
                title="指定交易功能不可用"
                type="error"
                description="请立即联系券商客服核实，或考虑更换支持指定交易功能的券商。"
                show-icon
              />
            </div>
          </el-form>
        </div>
      </el-card>

      <!-- 传承执行流程 -->
      <el-card header="传承执行流程" class="execution-flow" style="margin-top: 20px;">
        <el-steps :active="executionFlowStep" align-center>
          <el-step title="事件发生" description="失能或身后事件确认" />
          <el-step title="资产过户" description="凭法律文件办理过户" />
          <el-step title="投资管理继承" description="继承人接管投资管理" />
          <el-step title="系统延续" description="维持MAQuant系统运行" />
        </el-steps>
        
        <div class="flow-details" style="margin-top: 30px;">
          <div v-if="executionFlowStep === 1">
            <h4>第一步：事件发生</h4>
            <el-row :gutter="20">
              <el-col :span="12">
                <el-card shadow="hover">
                  <template #header>
                    <span style="color: #ff4d4f; font-weight: bold;">失能情况</span>
                  </template>
                  <div class="flow-content">
                    <p><strong>执行人：</strong>金融代理人</p>
                    <p><strong>所需文件：</strong></p>
                    <ul>
                      <li>持久授权书原件</li>
                      <li>医疗证明文件</li>
                      <li>代理人身份证明</li>
                    </ul>
                    <p><strong>操作：</strong>立即接管账户，依据MAQuant信号执行操作</p>
                  </div>
                </el-card>
              </el-col>
              <el-col :span="12">
                <el-card shadow="hover">
                  <template #header>
                    <span style="color: #ff4d4f; font-weight: bold;">身后情况</span>
                  </template>
                  <div class="flow-content">
                    <p><strong>执行人：</strong>指定受益人</p>
                    <p><strong>所需文件：</strong></p>
                    <ul>
                      <li>死亡证明</li>
                      <li>受益人身份证明</li>
                      <li>亲属关系证明</li>
                    </ul>
                    <p><strong>操作：</strong>联系券商办理资产过户</p>
                  </div>
                </el-card>
              </el-col>
            </el-row>
          </div>
          
          <div v-if="executionFlowStep === 2">
            <h4>第二步：资产过户</h4>
            <el-alert
              title="资产将依据指定交易设置直接、快速过户"
              type="success"
              description="无需通过复杂的遗产认证程序，大大简化流程。"
              show-icon
            />
            <div style="margin-top: 15px;">
              <p><strong>预计时间：</strong>1-3个工作日</p>
              <p><strong>所需费用：</strong>通常免费或少量手续费</p>
              <p><strong>注意事项：</strong>确保所有法律文件齐全有效</p>
            </div>
          </div>
          
          <div v-if="executionFlowStep === 3">
            <h4>第三步：投资管理继承</h4>
            <div class="management-guidance">
              <p><strong>给继承人的重要指引：</strong></p>
              <ol>
                <li>立即找到并阅读《投资宪法与执行手册》</li>
                <li>关注MAQuant的微信推送信号</li>
                <li>登录MAQuant App查看操作详情</li>
                <li>严格遵循操作流程执行</li>
                <li>账户中收到的所有股息自动再投资，严禁转出</li>
              </ol>
              
              <el-alert
                title="特别提醒"
                type="warning"
                description="在最初阶段，唯一要做的就是维持系统运行。继承人在完全理解系统后，再商议是否进行修订。"
                show-icon
                style="margin-top: 15px;"
              />
            </div>
          </div>
          
          <div v-if="executionFlowStep === 4">
            <h4>第四步：系统延续</h4>
            <div class="system-continuation">
              <p><strong>确保MAQuant系统持续运行：</strong></p>
              <ul>
                <li>维持系统服务器和数据库运行</li>
                <li>确保数据源接口正常</li>
                <li>定期进行系统维护</li>
                <li>备份重要数据和配置</li>
              </ul>
              
              <el-alert
                title="系统失效预案"
                type="info"
                description="若系统长期无法使用，立即启用Excel备用方案，手动实现再平衡算法。"
                show-icon
                style="margin-top: 15px;"
              />
            </div>
          </div>
          
          <div class="flow-actions" style="margin-top: 30px; text-align: center;">
            <el-button 
              v-if="executionFlowStep > 1" 
              @click="executionFlowStep--"
            >
              上一步
            </el-button>
            <el-button 
              type="primary" 
              @click="nextFlowStep"
              :disabled="executionFlowStep === 4"
            >
              {{ executionFlowStep === 4 ? '流程完成' : '下一步' }}
            </el-button>
          </div>
        </div>
      </el-card>

      <!-- 必须避免的陷阱 -->
      <el-card header="必须避免的陷阱" class="traps-avoidance" style="margin-top: 20px;">
        <el-alert
          title="以下行为将导致传承失败或产生法律风险"
          type="error"
          description="请严格遵守正确的传承规划方式。"
          show-icon
          :closable="false"
        />
        
        <div class="traps-list" style="margin-top: 15px;">
          <el-row :gutter="20">
            <el-col :span="8">
              <el-card shadow="hover" class="trap-card">
                <template #header>
                  <span style="color: #ff4d4f; font-weight: bold;">❌ 仅联名开户</span>
                </template>
                <div class="trap-content">
                  <p>一方去世后，账户可能被冻结，流程更复杂。</p>
                </div>
              </el-card>
            </el-col>
            <el-col :span="8">
              <el-card shadow="hover" class="trap-card">
                <template #header>
                  <span style="color: #ff4d4f; font-weight: bold;">❌ 告知交易密码</span>
                </template>
                <div class="trap-content">
                  <p>存在巨大法律和安全风险，必须通过正式法律授权。</p>
                </div>
              </el-card>
            </el-col>
            <el-col :span="8">
              <el-card shadow="hover" class="trap-card">
                <template #header>
                  <span style="color: #ff4d4f; font-weight: bold;">❌ 不做规划</span>
                </template>
                <div class="trap-content">
                  <p>资产将进入漫长的法定继承程序，期间系统失灵风险暴露。</p>
                </div>
              </el-card>
            </el-col>
          </el-row>
        </div>
        
        <div class="final-reminder" style="margin-top: 20px; text-align: center; padding: 15px; background: #fff2e8; border-radius: 4px;">
          <h4>📋 最终检查清单</h4>
          <p>请确认已完成以下所有事项：</p>
          <el-checkbox-group v-model="checklistItems">
            <el-checkbox label="证券账户指定交易配置完成" value="designation" />
            <el-checkbox label="遗嘱正式起草并公证" value="will" />
            <el-checkbox label="持久授权书签署完成" value="powerOfAttorney" />
            <el-checkbox label="《致家人操作指引》编写完成" value="familyGuide" />
            <el-checkbox label="所有法律文件妥善保管" value="documentsSafe" />
          </el-checkbox-group>
        </div>
      </el-card>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

// 关键法律工具
const legalTools = ref([
  {
    tool: '证券账户指定交易',
    purpose: '确保资产在身后直接过户给指定受益人，避免遗产认证',
    status: '未完成',
    deadline: '立即执行'
  },
  {
    tool: '遗嘱',
    purpose: '作为指定交易的有效补充，处理账户外财产',
    status: '未完成', 
    deadline: '1个月内'
  },
  {
    tool: '持久授权书',
    purpose: '确保失能时代理人能合法接管账户',
    status: '未完成',
    deadline: '1个月内'
  }
])

// 证券账户指定交易配置
const accountDesignation = ref({
  broker: '',
  account: '',
  designationAvailable: 'unknown'
})

const beneficiaries = ref([])

// 传承执行流程
const executionFlowStep = ref(1)

// 检查清单
const checklistItems = ref([])

// 方法
const getStatusTagType = (status: string) => {
  const typeMap: Record<string, string> = {
    '已完成': 'success',
    '进行中': 'warning',
    '未完成': 'danger'
  }
  return typeMap[status] || 'info'
}

const configureTool = (row: any) => {
  if (row.status === '未完成') {
    row.status = '进行中'
    ElMessage.success(`开始配置${row.tool}`)
    
    // 模拟配置过程
    setTimeout(() => {
      row.status = '已完成'
      ElMessage.success(`${row.tool}配置完成`)
    }, 2000)
  } else {
    ElMessageBox.alert(
      `${row.tool}配置详情：\n\n` +
      `状态：${row.status}\n` +
      `目的：${row.purpose}\n` +
      `期限：${row.deadline}`,
      '工具配置详情'
    )
  }
}

const addBeneficiary = () => {
  ElMessageBox.prompt('请输入受益人姓名', '添加受益人', {
    confirmButtonText: '确定',
    cancelButtonText: '取消'
  }).then(({ value }) => {
    beneficiaries.value.push({
      name: value,
      relationship: '',
      idCard: '',
      percentage: '50%'
    })
    ElMessage.success('受益人已添加')
  })
}

const editBeneficiary = (row: any) => {
  ElMessageBox.alert(
    `编辑受益人信息：\n\n` +
    `姓名：${row.name}\n` +
    `关系：${row.relationship}\n` +
    `身份证：${row.idCard}\n` +
    `比例：${row.percentage}`,
    '受益人信息'
  )
}

const saveDesignation = () => {
  ElMessage.success('指定交易配置已保存')
}

const nextFlowStep = () => {
  if (executionFlowStep.value < 4) {
    executionFlowStep.value++
  } else {
    ElMessage.success('传承执行流程学习完成')
  }
}

onMounted(() => {
  console.log('资产传承页面已加载')
})
</script>

<style scoped>
.inheritance-container {
  padding: 20px;
}

.inheritance-card {
  min-height: 600px;
}

.flow-content {
  padding: 10px;
}

.flow-content p {
  margin: 8px 0;
  color: #333;
}

.flow-content ul {
  margin: 8px 0;
  padding-left: 20px;
}

.flow-content li {
  margin: 5px 0;
  color: #666;
}

.management-guidance ol {
  margin: 10px 0;
  padding-left: 20px;
}

.management-guidance li {
  margin: 8px 0;
  color: #666;
}

.system-continuation ul {
  margin: 10px 0;
  padding-left: 20px;
}

.system-continuation li {
  margin: 8px 0;
  color: #666;
}

.trap-card {
  height: 120px;
}

.trap-content {
  text-align: center;
  padding: 10px;
}

.final-reminder {
  text-align: center;
}

.final-reminder h4 {
  margin: 0 0 10px 0;
  color: #d46b08;
}

.flow-actions {
  text-align: center;
}
</style>