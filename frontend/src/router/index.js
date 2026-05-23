import { createRouter, createWebHistory } from 'vue-router';
const router = createRouter({
    history: createWebHistory(),
    routes: [
        {
            path: '/',
            name: 'dashboard',
            component: () => import('@/views/DashboardView.vue')
        },
        {
            path: '/portfolio',
            name: 'portfolio',
            component: () => import('@/views/PortfolioView.vue')
        },
        {
            path: '/rebalance',
            name: 'rebalance',
            component: () => import('@/views/RebalanceView.vue')
        },
        {
            path: '/grid',
            name: 'grid',
            component: () => import('@/views/GridView.vue')
        },
        {
            path: '/history',
            name: 'history',
            component: () => import('@/views/HistoryView.vue')
        },
        {
            path: '/settings',
            name: 'settings',
            component: () => import('@/views/SettingsView.vue')
        },
        {
            path: '/risk',
            name: 'risk',
            component: () => import('@/views/RiskView.vue')
        },
        {
            path: '/wechat-push',
            name: 'wechat-push',
            component: () => import('@/views/WechatPushView.vue')
        },
        {
            path: '/operation',
            name: 'operation',
            component: () => import('@/views/OperationView.vue')
        },
        {
            path: '/sub-strategy',
            name: 'sub-strategy',
            component: () => import('@/views/SubStrategyView.vue')
        },
        {
            path: '/evaluation',
            name: 'evaluation',
            component: () => import('@/views/EvaluationView.vue')
        },
        {
            path: '/inheritance',
            name: 'inheritance',
            component: () => import('@/views/InheritanceView.vue')
        },
        {
            path: '/signal-priority',
            name: 'signal-priority',
            component: () => import('@/views/SignalPriorityView.vue')
        },
        {
            path: '/emergency-fund',
            name: 'emergency-fund',
            component: () => import('@/views/EmergencyFundView.vue')
        },
        {
            path: '/dividend',
            name: 'dividend',
            component: () => import('@/views/DividendView.vue')
        },
        {
            path: '/warning-signal',
            name: 'warning-signal',
            component: () => import('@/views/WarningSignalView.vue')
        },
        {
            path: '/alert-signal',
            name: 'alert-signal',
            component: () => import('@/views/AlertSignalView.vue')
        }
    ]
});
export default router;
