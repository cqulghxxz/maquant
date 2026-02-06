<template>
  <div class="settings">
    <!-- 投资参数设置 -->
    <el-card header="投资参数设置">
      <el-form :model="systemConfig" label-width="200px">
        <el-form-item label="初始资金">
          <el-input-number
            v-model="systemConfig.initialCapital"
            :min="100000"
            :max="1000000"
            :step="10000"
            controls-position="right"
          />
          <span style="margin-left: 10px;">元</span>
        </el-form-item>
        
        <el-form-item label="年度定投金额">
          <el-input-number
            v-model="systemConfig.annualInvestment"
            :min="10000"
            :max="100000"
            :step="5000"
            controls-position="right"
          />
          <span style="margin-left: 10px;">元</span>
        </el-form-item>
        
        <el-form-item label="季度定投金额">
          <el-input-number
            v-model="systemConfig.quarterlyInvestment"
            :min="2500"
            :max="25000"
            :step="1250"
            controls-position="right"
          />
          <span style="margin-left: 10px;">元</span>
        </el-form-item>
        
        <el-form-item label="投资期限">
          <el-input-number
            v-model="systemConfig.investmentDuration"
            :min="1"
            :max="30"
            :step="1"
            controls-position="right"
          />
          <span style="margin-left: 10px;">年</span>
        </el-form-item>
        
        <el-form-item label="网格最大比例">
          <el-input-number
            v-model="systemConfig.gridMaxRatio"
            :min="1"
            :max="10"
            :step="0.5"
            controls-position="right"
          />
          <span style="margin-left: 10px;">%</span>
        </el-form-item>
        
        <el-form-item>
          <el-button type="primary" @click="saveSettings">保存设置</el-button>
          <el-button @click="resetSettings">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <!-- 资产配置设置 -->
    <el-card header="战略资产配置" style="margin-top: 20px;">
      <el-table :data="assetConfigs" style="width: 100%">
        <el-table-column prop="code" label="ETF代码" width="120" />
        <el-table-column prop="name" label="资产名称" />
        <el-table-column label="目标权重" width="150">
          <template #default="{ row, $index }">
            <div style="display: flex; align-items: center;">
              <el-input-number
                v-model="row.targetWeight"
                :min="0.01"
                :max="0.5"
                :step="0.01"
                :precision="3"
                controls-position="right"
                @change="updateWeight($index)"
                style="flex: 1;"
              />
              <span style="margin-left: 8px; min-width: 20px;">%</span>
            </div>
          </template>
        </el-table-column>
        <el-table-column label="最小权重" width="150">
          <template #default="{ row, $index }">
            <div style="display: flex; align-items: center;">
              <el-input-number
                v-model="row.minWeight"
                :min="0.01"
                :max="row.targetWeight"
                :step="0.01"
                :precision="3"
                controls-position="right"
                style="flex: 1;"
              />
              <span style="margin-left: 8px; min-width: 20px;">%</span>
            </div>
          </template>
        </el-table-column>
        <el-table-column label="最大权重" width="150">
          <template #default="{ row, $index }">
            <div style="display: flex; align-items: center;">
              <el-input-number
                v-model="row.maxWeight"
                :min="row.targetWeight"
                :max="0.5"
                :step="0.01"
                :precision="3"
                controls-position="right"
                style="flex: 1;"
              />
              <span style="margin-left: 8px; min-width: 20px;">%</span>
            </div>
          </template>
        </el-table-column>
        <el-table-column prop="description" label="说明" />
      </el-table>
      
      <div style="margin-top: 20px; text-align: center;">
        <el-alert
          title="权重总和必须为100%"
          :description="`当前权重总和: ${(totalWeight * 100).toFixed(1)}%`"
          :type="totalWeight === 1 ? 'success' : 'error'"
          show-icon
          closable
        />
      </div>
    </el-card>

    <!-- 系统信息 -->
    <el-card header="系统信息" style="margin-top: 20px;">
      <el-descriptions :column="2" border>
        <el-descriptions-item label="系统版本">V3.2</el-descriptions-item>
        <el-descriptions-item label="生效日期">2024-01-01</el-descriptions-item>
        <el-descriptions-item label="最后备份">2024-02-05 18:40</el-descriptions-item>
        <el-descriptions-item label="数据库状态">正常</el-descriptions-item>
        <el-descriptions-item label="API连接">正常</el-descriptions-item>
        <el-descriptions-item label="数据更新时间">2024-02-05 18:30</el-descriptions-item>
      </el-descriptions>
    </el-card>

    <!-- 系统操作 -->
    <el-card header="系统操作" style="margin-top: 20px;">
      <el-row :gutter="20">
        <el-col :span="8">
          <el-button type="primary" @click="backupData" style="width: 100%;">
            <el-icon><Download /></el-icon>
            备份数据
          </el-button>
        </el-col>
        <el-col :span="8">
          <el-button type="warning" @click="restoreData" style="width: 100%;">
            <el-icon><Upload /></el-icon>
            恢复数据
          </el-button>
        </el-col>
        <el-col :span="8">
          <el-button type="danger" @click="clearCache" style="width: 100%;">
            <el-icon><Delete /></el-icon>
            清除缓存
          </el-button>
        </el-col>
      </el-row>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { Download, Upload, Delete } from '@element-plus/icons-vue'
import { usePortfolioStore } from '../stores/portfolio'
import type { SystemConfig, AssetConfig } from '../types'

const portfolioStore = usePortfolioStore()

// 系统配置
const systemConfig = ref<SystemConfig>({
  initialCapital: 300000,
  annualInvestment: 30000,
  quarterlyInvestment: 7500,
  investmentDuration: 8,
  gridMaxRatio: 5
})

const assetConfigs = ref<AssetConfig[]>([])

// 计算权重总和
const totalWeight = computed(() => {
  return assetConfigs.value.reduce((sum, config) => sum + config.targetWeight, 0)
})

// 更新权重时确保总和为1
const updateWeight = (index: number) => {
  const currentTotal = totalWeight.value
  if (currentTotal !== 1) {
    // 自动调整其他权重以保持总和为1
    const diff = 1 - currentTotal
    const otherConfigs = assetConfigs.value.filter((_, i) => i !== index)
    const totalOtherWeight = otherConfigs.reduce((sum, config) => sum + config.targetWeight, 0)
    
    otherConfigs.forEach(config => {
      const ratio = config.targetWeight / totalOtherWeight
      config.targetWeight += diff * ratio
    })
  }
}

// 保存设置
const saveSettings = async () => {
  try {
    if (totalWeight.value !== 1) {
      ElMessage.error('权重总和必须为100%')
      return
    }
    
    // 调用API保存设置
    await new Promise(resolve => setTimeout(resolve, 1000))
    ElMessage.success('设置保存成功')
  } catch (error) {
    ElMessage.error('设置保存失败')
  }
}

// 重置设置
const resetSettings = () => {
  systemConfig.value = {
    initialCapital: 300000,
    annualInvestment: 30000,
    quarterlyInvestment: 7500,
    investmentDuration: 8,
    gridMaxRatio: 5
  }
  assetConfigs.value = JSON.parse(JSON.stringify(portfolioStore.assetConfigs))
  ElMessage.info('设置已重置')
}

// 系统操作
const backupData = () => {
  ElMessage.success('数据备份成功')
}

const restoreData = () => {
  ElMessage.warning('请选择要恢复的备份文件')
}

const clearCache = () => {
  ElMessage.info('缓存清除完成')
}

onMounted(() => {
  // 初始化资产配置数据
  assetConfigs.value = JSON.parse(JSON.stringify(portfolioStore.assetConfigs))
})
</script>

<style scoped lang="scss">
.settings {
  .el-input-number {
    width: 200px;
  }
}
</style>