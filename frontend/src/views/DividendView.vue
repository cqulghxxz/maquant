<template>
  <div class="dividend-container">
    <el-card header="红利处理与股息再投资管理" class="dividend-card">
      <!-- 核心原则提醒 -->
      <el-alert
        title="核心原则：所有股息收入必须用于再投资，维持复利效应与战略资产配置"
        type="warning"
        description="股息是组合的内生性增长，严禁转出消费或闲置。所有股息收入将在季度再平衡时自动按目标权重配置。"
        show-icon
        :closable="false"
        style="margin-bottom: 20px;"
      />
      
      <!-- 股息概览 -->
      <el-row :gutter="20" class="dividend-overview">
        <el-col :span="6">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #1890ff; font-weight: bold;">年度股息收入</span>
            </template>
            <div class="dividend-stat">
              <div class="stat-value">¥{{ formatAmount(annualDividend) }}</div>
              <div class="stat-label">本年累计</div>
              <el-progress 
                :percentage="annualProgress" 
                status="success"
                style="margin-top: 10px;"
              />
            </div>
          </el-card>
        </el-col>
        
        <el-col :span="6">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #1890ff; font-weight: bold;">季度股息</span>
            </template>
            <div class="dividend-stat">
              <div class="stat-value">¥{{ formatAmount(quarterDividend) }}</div>
              <div class="stat-label">本季度累计</div>
              <div class="stat-trend">
                <el-tag :type="quarterTrend > 0 ? 'success' : 'danger'" size="small">
                  {{ quarterTrend > 0 ? '↑' : '↓' }} {{ Math.abs(quarterTrend) }}%
                </el-tag>
              </div>
            </div>
          </el-card>
        </el-col>
        
        <el-col :span="6">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #1890ff; font-weight: bold;">股息收益率</span>
            </template>
            <div class="dividend-stat">
              <div class="stat-value">{{ dividendYield }}%</div>
              <div class="stat-label">组合整体</div>
              <div class="stat-comparison">
                市场平均: 2.5%
              </div>
            </div>
          </el-card>
        </el-col>
        
        <el-col :span="6">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #1890ff; font-weight: bold;">再投资状态</span>
            </template>
            <div class="dividend-stat">
              <div class="stat-value">{{ reinvestmentStatus ? '正常' : '待处理' }}</div>
              <div class="stat-label">股息再投资</div>
              <el-tag :type="reinvestmentStatus ? 'success' : 'warning'" size="small">
                {{ reinvestmentStatus ? '已配置' : '待再平衡' }}
              </el-tag>
            </div>
          </el-card>
        </el-col>
      </el-row>

      <!-- ETF股息分布 -->
      <el-card header="ETF股息分布" class="etf-distribution" style="margin-top: 20px;">
        <el-table :data="etfDividendData" style="width: 100%">
          <el-table-column prop="etfCode" label="ETF代码" width="120" />
          <el-table-column prop="etfName" label="ETF名称" width="150" />
          <el-table-column prop="annualDividend" label="年度股息" width="120">
            <template #default="{ row }">
              ¥{{ formatAmount(row.annualDividend) }}
            </template>
          </el-table-column>
          <el-table-column prop="dividendYield" label="股息率" width="100">
            <template #default="{ row }">
              {{ row.dividendYield }}%
            </template>
          </el-table-column>
          <el-table-column prop="lastPayment" label="最后发放" width="120" />
          <el-table-column prop="nextPayment" label="预计下次" width="120" />
          <el-table-column prop="status" label="状态" width="100">
            <template #default="{ row }">
              <el-tag :type="row.status === '正常' ? 'success' : 'warning'" size="small">
                {{ row.status }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作" width="120">
            <template #default="{ row }">
              <el-button link @click="viewDividendHistory(row)">
                历史记录
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-card>

      <!-- 股息再投资流程 -->
      <el-card header="股息再投资流程" class="reinvestment-process" style="margin-top: 20px;">
        <el-steps :active="reinvestmentStep" align-center>
          <el-step title="股息到账" description="ETF发放现金股息到证券账户" />
          <el-step title="自动纳入" description="股息自动成为总资产现金部分" />
          <el-step title="再平衡计算" description="季度再平衡时按目标权重配置" />
          <el-step title="自动投资" description="通过再平衡算法实现股息再投资" />
          <el-step title="记录归档" description="完整的股息再投资记录归档" />
        </el-steps>
        
        <div class="process-explanation" style="margin-top: 20px; padding: 15px; background: #f5f7fa; border-radius: 4px;">
          <h4>📋 股息再投资核心机制</h4>
          <p><strong>关键原则：</strong>所有股息收入必须通过季度再平衡实现自动再投资，严禁转出消费或闲置。</p>
          <p><strong>执行流程：</strong></p>
          <ol>
            <li>股息到账后成为"当前总资产"中的现金部分</li>
            <li>在季度定投再平衡计算时，所有未投资现金（包括累计股息）均通过【再平衡核心算法】自动按目标权重配置</li>
            <li>实现股息的无缝再投资，维持复利效应与战略资产配置</li>
          </ol>
        </div>
      </el-card>

      <!-- 股息纪律检查 -->
      <el-card header="股息纪律检查" class="discipline-check" style="margin-top: 20px;">
        <el-row :gutter="20">
          <el-col :span="12">
            <el-alert
              title="股息转出消费检查"
              :type="dividendWithdrawalCheck ? 'success' : 'error'"
              :description="dividendWithdrawalCheck ? '✓ 未发现股息转出消费记录' : '✗ 发现股息转出消费违规'"
              show-icon
              :closable="false"
            />
          </el-col>
          <el-col :span="12">
            <el-alert
              title="股息闲置检查"
              :type="dividendIdleCheck ? 'success' : 'warning'"
              :description="dividendIdleCheck ? '✓ 股息及时纳入再投资' : '⚠ 发现股息闲置未及时投资'"
              show-icon
              :closable="false"
            />
          </el-col>
        </el-row>
        
        <div class="check-actions" style="margin-top: 15px; text-align: center;">
          <el-button type="primary" @click="runDisciplineCheck">
            <el-icon><Refresh /></el-icon>
            执行纪律检查
          </el-button>
          <el-button type="info" @click="viewDisciplineReport">
            <el-icon><Document /></el-icon>
            查看检查报告
          </el-button>
        </div>
      </el-card>

      <!-- 股息历史记录 -->
      <el-card header="股息历史记录" class="dividend-history" style="margin-top: 20px;">
        <el-table :data="dividendHistory" style="width: 100%">
          <el-table-column prop="date" label="发放日期" width="120" />
          <el-table-column prop="etfCode" label="ETF代码" width="100" />
          <el-table-column prop="amount" label="股息金额" width="120">
            <template #default="{ row }">
              ¥{{ formatAmount(row.amount) }}
            </template>
          </el-table-column>
          <el-table-column prop="reinvestmentDate" label="再投资日期" width="120" />
          <el-table-column prop="reinvestmentAmount" label="再投资金额" width="120">
            <template #default="{ row }">
              ¥{{ formatAmount(row.reinvestmentAmount) }}
            </template>
          </el-table-column>
          <el-table-column prop="status" label="状态" width="100">
            <template #default="{ row }">
              <el-tag :type="getStatusTagType(row.status)" size="small">
                {{ row.status }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="详情" width="80">
            <template #default="{ row }">
              <el-button link @click="viewDividendDetail(row)">查看</el-button>
            </template>
          </el-table-column>
        </el-table>
        
        <div class="pagination-container" style="margin-top: 15px; text-align: right;">
          <el-pagination
            :current-page="currentPage"
            :page-size="pageSize"
            :total="totalRecords"
            layout="total, prev, pager, next"
            @current-change="handlePageChange"
          />
        </div>
      </el-card>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { ElMessage } from 'element-plus'

// 股息统计数据
const annualDividend = ref(8500)
const quarterDividend = ref(2100)
const quarterTrend = ref(12.5)
const dividendYield = ref(2.8)
const reinvestmentStatus = ref(true)

// ETF股息分布数据
const etfDividendData = ref([
  {
    etfCode: '510330',
    etfName: '沪深300ETF',
    annualDividend: 3200,
    dividendYield: 3.2,
    lastPayment: '2024-12-15',
    nextPayment: '2025-06-15',
    status: '正常'
  },
  {
    etfCode: '159915',
    etfName: '创业板ETF',
    annualDividend: 1800,
    dividendYield: 2.1,
    lastPayment: '2024-12-20',
    nextPayment: '2025-06-20',
    status: '正常'
  },
  {
    etfCode: '510500',
    etfName: '中证500ETF',
    annualDividend: 1500,
    dividendYield: 2.5,
    lastPayment: '2024-12-10',
    nextPayment: '2025-06-10',
    status: '正常'
  },
  {
    etfCode: '513100',
    etfName: '纳指ETF',
    annualDividend: 1200,
    dividendYield: 1.8,
    lastPayment: '2024-12-25',
    nextPayment: '2025-06-25',
    status: '正常'
  },
  {
    etfCode: '159920',
    etfName: '恒生ETF',
    annualDividend: 800,
    dividendYield: 3.5,
    lastPayment: '2024-12-05',
    nextPayment: '2025-06-05',
    status: '正常'
  }
])

// 股息纪律检查
const dividendWithdrawalCheck = ref(true)
const dividendIdleCheck = ref(true)

// 股息历史记录
const dividendHistory = ref([
  {
    date: '2024-12-15',
    etfCode: '510330',
    amount: 800,
    reinvestmentDate: '2025-01-01',
    reinvestmentAmount: 800,
    status: '已完成'
  },
  {
    date: '2024-12-20',
    etfCode: '159915',
    amount: 450,
    reinvestmentDate: '2025-01-01',
    reinvestmentAmount: 450,
    status: '已完成'
  },
  {
    date: '2024-12-10',
    etfCode: '510500',
    amount: 375,
    reinvestmentDate: '2025-01-01',
    reinvestmentAmount: 375,
    status: '已完成'
  }
])

// 分页数据
const currentPage = ref(1)
const pageSize = ref(10)
const totalRecords = ref(25)

// 再投资流程状态
const reinvestmentStep = ref(3)

// 计算属性
const annualProgress = computed(() => {
  return Math.round((annualDividend.value / 10000) * 100)
})

// 方法
const formatAmount = (amount: number) => {
  return amount.toLocaleString('zh-CN')
}

const getStatusTagType = (status: string) => {
  const statusMap: Record<string, string> = {
    '已完成': 'success',
    '进行中': 'warning',
    '待处理': 'info',
    '异常': 'danger'
  }
  return statusMap[status] || 'info'
}

const viewDividendHistory = (row: any) => {
  ElMessage.info(`查看 ${row.etfName} 的股息历史记录`)
}

const runDisciplineCheck = () => {
  ElMessage.success('股息纪律检查已完成')
}

const viewDisciplineReport = () => {
  ElMessage.info('查看股息纪律检查报告')
}

const viewDividendDetail = (row: any) => {
  ElMessage.info(`查看股息详情：${row.etfCode} - ${row.date}`)
}

const handlePageChange = (page: number) => {
  currentPage.value = page
  ElMessage.info(`切换到第 ${page} 页`)
}

onMounted(() => {
  console.log('股息管理页面已加载')
})
</script>

<style scoped>
.dividend-container {
  padding: 20px;
}

.dividend-card {
  min-height: 800px;
}

.dividend-stat {
  text-align: center;
  padding: 10px 0;
}

.stat-value {
  font-size: 24px;
  font-weight: bold;
  color: #1890ff;
  margin-bottom: 5px;
}

.stat-label {
  font-size: 14px;
  color: #666;
  margin-bottom: 5px;
}

.stat-trend,
.stat-comparison {
  font-size: 12px;
  color: #999;
}

.process-explanation {
  line-height: 1.6;
}

.process-explanation h4 {
  margin-bottom: 10px;
  color: #333;
}

.process-explanation ol {
  margin-left: 20px;
  margin-top: 10px;
}

.check-actions {
  text-align: center;
}

.pagination-container {
  text-align: right;
}
</style>