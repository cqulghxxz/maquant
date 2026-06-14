<template>
  <div id="app">
    <el-container class="app-container">
      <!-- 浅色侧边栏 -->
      <el-aside :width="isCollapsed ? '68px' : '232px'" class="sidebar">
        <div class="sidebar-header">
          <div class="logo-block">
            <div class="logo-mark">M</div>
            <transition name="fade">
              <div v-show="!isCollapsed" class="logo-text">
                <span class="logo-name">MAQuant</span>
                <span class="logo-sub">量化投资</span>
              </div>
            </transition>
          </div>
        </div>

        <div class="menu-area">
          <el-menu
            :default-active="activeMenu"
            class="nav-menu"
            :collapse="isCollapsed"
            :collapse-transition="false"
            @select="handleMenuSelect"
          >
            <!-- 总览 -->
            <el-menu-item index="dashboard">
              <el-icon><House /></el-icon>
              <template #title>组合总览</template>
            </el-menu-item>

            <!-- 投资配置 -->
            <el-sub-menu index="invest-config">
              <template #title>
                <el-icon><PieChart /></el-icon>
                <span>投资配置</span>
              </template>
              <el-menu-item index="portfolio">战略资产配置</el-menu-item>
              <el-menu-item index="settings">组合参数</el-menu-item>
              <el-menu-item index="evaluation">投资原则</el-menu-item>
            </el-sub-menu>

            <!-- 投资策略 -->
            <el-sub-menu index="invest-strategy">
              <template #title>
                <el-icon><Refresh /></el-icon>
                <span>投资策略</span>
              </template>
              <el-menu-item index="rebalance">再平衡</el-menu-item>
              <el-menu-item index="grid">网格策略</el-menu-item>
              <el-menu-item index="dividend">股息策略</el-menu-item>
            </el-sub-menu>

            <!-- 风险管理 -->
            <el-sub-menu index="risk-mgmt">
              <template #title>
                <el-icon><Warning /></el-icon>
                <span>风险管理</span>
              </template>
              <el-menu-item index="risk">风险监控</el-menu-item>
              <el-menu-item index="emergency-fund">应急资金</el-menu-item>
            </el-sub-menu>

            <!-- 信号管理 -->
            <el-sub-menu index="signal-mgmt">
              <template #title>
                <el-icon><Bell /></el-icon>
                <span>信号管理</span>
              </template>
              <el-menu-item index="operation">交易信号</el-menu-item>
              <el-menu-item index="warning-signal">警告信号</el-menu-item>
              <el-menu-item index="alert-signal">报警信号</el-menu-item>
              <el-menu-item index="signal-priority">信号等级</el-menu-item>
            </el-sub-menu>

            <!-- 交易历史 -->
            <el-menu-item index="history">
              <el-icon><Histogram /></el-icon>
              <template #title>交易历史</template>
            </el-menu-item>

            <!-- 系统 -->
            <el-sub-menu index="system-mgmt">
              <template #title>
                <el-icon><Setting /></el-icon>
                <span>系统管理</span>
              </template>
              <el-menu-item index="wechat-push">微信推送</el-menu-item>
              <el-menu-item index="inheritance">资产传承</el-menu-item>
              <el-menu-item index="sub-strategy">附属策略</el-menu-item>
            </el-sub-menu>
          </el-menu>
        </div>

        <div class="sidebar-footer">
          <div class="collapse-toggle" @click="isCollapsed = !isCollapsed">
            <el-icon :class="{ rotated: isCollapsed }"><Expand /></el-icon>
          </div>
        </div>
      </el-aside>

      <!-- 主内容 -->
      <el-container>
        <el-header class="main-header">
          <div class="header-left">
            <div class="page-title">{{ pageTitle }}</div>
          </div>
          <div class="header-right">
            <span class="today">{{ currentDateStr }}</span>
            <div class="user-block">
              <div class="avatar">A</div>
              <div class="user-meta">
                <span class="user-name">管理员</span>
                <span class="user-role">量化投资师</span>
              </div>
            </div>
          </div>
        </el-header>

        <el-main class="main-content">
          <router-view />
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import {
  House, PieChart, Refresh, Histogram, Setting,
  Warning, Bell, Expand
} from '@element-plus/icons-vue'

const route = useRoute()
const router = useRouter()

const isCollapsed = ref(false)
const activeMenu = computed(() => route.name as string)

const pageTitle = computed(() => {
  const map: Record<string, string> = {
    dashboard: '组合总览',
    portfolio: '战略资产配置',
    settings: '组合参数',
    evaluation: '投资原则',
    operation: '交易信号',
    'warning-signal': '警告信号',
    'alert-signal': '报警信号',
    rebalance: '再平衡',
    grid: '网格策略',
    dividend: '股息策略',
    risk: '风险监控',
    'emergency-fund': '应急资金',
    'signal-priority': '信号等级',
    'wechat-push': '微信推送',
    inheritance: '资产传承',
    'sub-strategy': '附属策略',
    history: '交易历史'
  }
  return map[route.name as string] || 'MAQuant'
})

const currentDateStr = computed(() => {
  const d = new Date()
  const weekdays = ['周日', '周一', '周二', '周三', '周四', '周五', '周六']
  return `${d.getFullYear()} 年 ${d.getMonth() + 1} 月 ${d.getDate()} 日 · ${weekdays[d.getDay()]}`
})

const handleMenuSelect = (key: string) => {
  router.push({ name: key })
}
</script>

<style scoped lang="scss">
#app { height: 100vh; overflow: hidden; background: #f8fafc; }
.app-container { height: 100vh; }

/* ================ 侧边栏 ================ */
.sidebar {
  background: #ffffff;
  border-right: 1px solid #e2e8f0;
  display: flex;
  flex-direction: column;
  transition: width 0.2s ease;
}

.sidebar-header {
  padding: 20px 18px 14px;
  border-bottom: 1px solid #f1f5f9;
}

.logo-block {
  display: flex;
  align-items: center;
  gap: 10px;
  min-height: 32px;
}

.logo-mark {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  background: #0f172a;
  color: #fff;
  font-weight: 700;
  font-size: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  letter-spacing: -0.02em;
}

.logo-text {
  display: flex;
  flex-direction: column;
  line-height: 1.2;
  overflow: hidden;
  white-space: nowrap;
}
.logo-name { font-size: 15px; font-weight: 700; color: #0f172a; letter-spacing: -0.02em; }
.logo-sub { font-size: 11px; color: #94a3b8; margin-top: 2px; }

.menu-area {
  flex: 1;
  overflow-y: auto;
  padding: 10px 10px 10px;
}

/* 覆盖 Element Plus 菜单样式，走极简浅色风 */
.nav-menu {
  border-right: none !important;
  background: transparent !important;

  :deep(.el-menu-item),
  :deep(.el-sub-menu__title) {
    height: 40px !important;
    line-height: 40px !important;
    padding: 0 10px !important;
    margin: 2px 0 !important;
    border-radius: 6px !important;
    font-size: 13.5px !important;
    color: #475569 !important;
    font-weight: 500;

    .el-icon { color: #64748b; font-size: 15px; margin-right: 10px; }

    &:hover {
      background: #f8fafc !important;
      color: #0f172a !important;

      .el-icon { color: #0f172a; }
    }
  }

  :deep(.el-menu-item.is-active) {
    background: #0f172a !important;
    color: #ffffff !important;

    .el-icon { color: #ffffff; }

    &:hover {
      background: #1e293b !important;
      color: #fff !important;
      .el-icon { color: #fff; }
    }
  }

  :deep(.el-sub-menu .el-menu-item) {
    padding-left: 46px !important;
    height: 36px !important;
    line-height: 36px !important;
    font-size: 12.5px !important;
    color: #64748b !important;

    &.is-active {
      background: #f1f5f9 !important;
      color: #0f172a !important;
    }
  }
}

.sidebar-footer {
  border-top: 1px solid #f1f5f9;
  padding: 10px 14px;
}

.collapse-toggle {
  width: 36px;
  height: 36px;
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  color: #94a3b8;
  transition: background 0.15s ease, color 0.15s ease;

  .el-icon { font-size: 15px; transition: transform 0.2s ease; }
  .el-icon.rotated { transform: rotate(180deg); }

  &:hover { background: #f8fafc; color: #0f172a; }
}

/* ================ 顶部 header ================ */
.main-header {
  height: 64px;
  background: #ffffff;
  border-bottom: 1px solid #e2e8f0;
  padding: 0 32px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.header-left {
  display: flex;
  align-items: baseline;
  gap: 12px;
}

.page-title {
  font-size: 18px;
  font-weight: 700;
  color: #0f172a;
  letter-spacing: -0.02em;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 24px;
}

.today {
  font-size: 12.5px;
  color: #64748b;
}

.user-block {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 4px 12px 4px 4px;
  border-radius: 24px;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  transition: background 0.15s ease;
  cursor: pointer;

  &:hover { background: #f1f5f9; }
}

.avatar {
  width: 30px;
  height: 30px;
  border-radius: 8px;
  background: #e2e8f0;
  color: #0f172a;
  font-weight: 700;
  font-size: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.user-meta {
  display: flex;
  flex-direction: column;
  line-height: 1.2;
}
.user-name { font-size: 13px; font-weight: 600; color: #0f172a; }
.user-role { font-size: 10.5px; color: #94a3b8; margin-top: 2px; }

/* ================ 主内容 ================ */
.main-content {
  padding: 28px 32px;
  background: #f8fafc;
  overflow-y: auto;
}

.fade-enter-active, .fade-leave-active { transition: opacity 0.2s ease; }
.fade-enter-from, .fade-leave-to { opacity: 0; }

@media (max-width: 900px) {
  .main-header { padding: 0 20px; }
  .main-content { padding: 20px; }
  .today { display: none; }
}
</style>
