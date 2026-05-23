import { ref, computed, onMounted } from 'vue';
import { ElMessage, ElMessageBox } from 'element-plus';
import { Warning, InfoFilled, SuccessFilled, TrendCharts } from '@element-plus/icons-vue';
import RiskCard from '@/components/RiskCard.vue';
import ValveCard from '@/components/ValveCard.vue';
import DeviationTable from '@/components/DeviationTable.vue';
import AlertTimeline from '@/components/AlertTimeline.vue';
const activeValveTab = ref('bubble');
const portfolioDrawdown = ref(0.12);
const drawdownRules = ref([
    { level: '黄色预警', threshold: '>15%', thresholdValue: 0.15, action: '检查持仓，准备备用现金流，审视风控规则', tagType: 'warning' },
    { level: '橙色预警', threshold: '>25%', thresholdValue: 0.25, action: '严格执行阈值再平衡，定投金额上浮50%', tagType: 'warning' }
]);
const bubbleValveTriggered = ref(false);
const fundamentalValveTriggered = ref(false);
const liquidityValveTriggered = ref(false);
const smartInvestmentTriggered = ref(true);
const canReturnToMarket = ref(false);
const getDrawdownClass = (drawdown) => {
    if (drawdown > 0.25)
        return 'drawdown-critical';
    if (drawdown > 0.15)
        return 'drawdown-warning';
    return 'drawdown-normal';
};
const getDrawdownStatus = (drawdown) => {
    if (drawdown > 0.25)
        return '橙色预警';
    if (drawdown > 0.15)
        return '黄色预警';
    return '安全状态';
};
const getDrawdownStatusClass = (drawdown) => {
    if (drawdown > 0.25)
        return 'status-critical';
    if (drawdown > 0.15)
        return 'status-warning';
    return 'status-normal';
};
const executeBubbleValve = () => {
    ElMessageBox.confirm('确定执行泡沫止盈阀操作吗？', '确认止盈', { type: 'warning' })
        .then(() => ElMessage.success('泡沫止盈阀已执行：权重降至目标75%'));
};
const executeFundamentalValve = () => {
    ElMessageBox.confirm('确定执行基本面止损阀操作吗？', '确认止损', { type: 'warning' })
        .then(() => ElMessage.success('基本面止损阀已执行：无条件置换持仓'));
};
const executeLiquidityValve = () => {
    ElMessageBox.confirm('确定执行流动性减仓阀操作吗？', '确认减仓', { type: 'warning' })
        .then(() => ElMessage.success('流动性减仓阀已执行：权益仓位90%→70%'));
};
const executeReturnToMarket = () => {
    ElMessageBox.confirm('确定执行返场机制吗？', '确认返场', { type: 'success' })
        .then(() => ElMessage.success('返场机制已执行：仓位逐步复位'));
};
const hasThresholdBreach = computed(() => deviationData.value.some(item => item.currentWeight < item.minWeight || item.currentWeight > item.maxWeight));
const thresholdBreachCount = computed(() => deviationData.value.filter(item => item.currentWeight < item.minWeight || item.currentWeight > item.maxWeight).length);
const thresholdBreachAssets = computed(() => deviationData.value.filter(item => item.currentWeight < item.minWeight || item.currentWeight > item.maxWeight));
const executeThresholdRebalance = () => {
    ElMessageBox.confirm('确定要执行阈值再平衡操作吗？<br><br>⚠️ 此操作将：<br>• 触发紧急风险控制机制<br>• 将偏离资产精确调整至目标权重<br>• 当期投入资金设置为0元<br>• 生成详细操作清单', '确认阈值再平衡', { confirmButtonText: '立即执行', cancelButtonText: '取消', type: 'warning', dangerouslyUseHTMLString: true }).then(() => {
        ElMessage.success('阈值再平衡操作已触发，正在生成操作清单...');
        setTimeout(() => ElMessage.success('阈值再平衡操作完成！偏离资产已调整至目标权重'), 2000);
    }).catch(() => ElMessage.info('已取消阈值再平衡操作'));
};
const refreshRiskStatus = () => ElMessage.info('风险状态已刷新');
const deviationData = ref([
    { etfCode: '510330.XSHG', etfName: '沪深300ETF', currentWeight: 0.28, targetWeight: 0.30, minWeight: 0.25, maxWeight: 0.35, deviation: -0.02 },
    { etfCode: '159915.XSHE', etfName: '创业板ETF', currentWeight: 0.22, targetWeight: 0.20, minWeight: 0.14, maxWeight: 0.26, deviation: 0.02 },
    { etfCode: '510500.XSHG', etfName: '中证500ETF', currentWeight: 0.13, targetWeight: 0.15, minWeight: 0.10, maxWeight: 0.20, deviation: -0.02 },
    { etfCode: '513100.XSHG', etfName: '纳指ETF', currentWeight: 0.16, targetWeight: 0.15, minWeight: 0.09, maxWeight: 0.21, deviation: 0.01 },
    { etfCode: '159920.XSHE', etfName: '恒生ETF', currentWeight: 0.11, targetWeight: 0.10, minWeight: 0.05, maxWeight: 0.15, deviation: 0.01 },
    { etfCode: '511260.XSHG', etfName: '国债ETF', currentWeight: 0.10, targetWeight: 0.10, minWeight: 0.07, maxWeight: 0.13, deviation: 0.00 }
]);
const riskAlerts = ref([
    { id: 1, title: '权重偏离预警', description: '沪深300ETF权重已接近容忍区间下限', level: '中等', timestamp: '2024-01-15 14:30:25', read: false },
    { id: 2, title: '再平衡操作完成', description: '季度定投再平衡操作已成功执行', level: '信息', timestamp: '2024-01-10 09:15:30', read: true },
    { id: 3, title: '网格策略破网', description: '创业板ETF网格策略已破网，持仓已合并回主组合', level: '警告', timestamp: '2024-01-05 16:45:12', read: false }
]);
const auditLogs = ref([
    { id: 1, timestamp: '2024-01-15 14:30:25', operation: '再平衡', user: '系统', details: '执行阈值再平衡操作，调整沪深300ETF持仓', status: '成功' },
    { id: 2, timestamp: '2024-01-10 09:15:30', operation: '定投', user: '系统', details: '执行季度定投再平衡，投入资金7500元', status: '成功' },
    { id: 3, timestamp: '2024-01-05 16:45:12', operation: '网格交易', user: '系统', details: '创业板ETF网格策略破网，持仓合并回主组合', status: '成功' },
    { id: 4, timestamp: '2024-01-01 10:00:00', operation: '配置修改', user: '管理员', details: '修改战略资产配置权重', status: '成功' }
]);
const currentPage = ref(1);
const pageSize = ref(10);
const totalAuditLogs = ref(40);
const highRiskCount = computed(() => deviationData.value.filter(item => Math.abs(item.deviation) > 0.05).length);
const mediumRiskCount = computed(() => deviationData.value.filter(item => Math.abs(item.deviation) > 0.02 && Math.abs(item.deviation) <= 0.05).length);
const lowRiskCount = computed(() => deviationData.value.filter(item => Math.abs(item.deviation) <= 0.02).length);
const totalRiskEvents = computed(() => riskAlerts.value.filter(alert => !alert.read).length);
const handleRebalance = (row) => {
    ElMessageBox.confirm(`确定要立即对 ${row.etfName} 执行再平衡操作吗？`, '确认再平衡', { confirmButtonText: '确定', cancelButtonText: '取消', type: 'warning' })
        .then(() => ElMessage.success(`已触发 ${row.etfName} 再平衡操作`))
        .catch(() => ElMessage.info('已取消再平衡操作'));
};
const handleAlertAction = (alert) => ElMessage.info(`查看风险警报详情：${alert.title}`);
const markAsRead = (alert) => { alert.read = true; ElMessage.success('警报已标记为已读'); };
const viewAuditDetails = (row) => ElMessageBox.alert(row.details, '操作详情');
const handleSizeChange = (val) => { pageSize.value = val; };
const handleCurrentChange = (val) => { currentPage.value = val; };
const initializeRiskData = () => { };
onMounted(() => {
    if (import.meta.env.MODE === 'development')
        console.log('风险监控页面已加载');
    initializeRiskData();
});
debugger; /* PartiallyEnd: #3632/scriptSetup.vue */
const __VLS_ctx = {};
let __VLS_components;
let __VLS_directives;
/** @type {__VLS_StyleScopedClasses['drawdown-warning']} */ ;
/** @type {__VLS_StyleScopedClasses['audit-log']} */ ;
// CSS variable injection 
// CSS variable injection end 
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "risk-monitoring" },
});
const __VLS_0 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_1 = __VLS_asFunctionalComponent(__VLS_0, new __VLS_0({
    header: "风控阀管理",
    ...{ class: "safety-valves-card" },
    ...{ style: {} },
}));
const __VLS_2 = __VLS_1({
    header: "风控阀管理",
    ...{ class: "safety-valves-card" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_1));
__VLS_3.slots.default;
const __VLS_4 = {}.ElTabs;
/** @type {[typeof __VLS_components.ElTabs, typeof __VLS_components.elTabs, typeof __VLS_components.ElTabs, typeof __VLS_components.elTabs, ]} */ ;
// @ts-ignore
const __VLS_5 = __VLS_asFunctionalComponent(__VLS_4, new __VLS_4({
    modelValue: (__VLS_ctx.activeValveTab),
}));
const __VLS_6 = __VLS_5({
    modelValue: (__VLS_ctx.activeValveTab),
}, ...__VLS_functionalComponentArgsRest(__VLS_5));
__VLS_7.slots.default;
const __VLS_8 = {}.ElTabPane;
/** @type {[typeof __VLS_components.ElTabPane, typeof __VLS_components.elTabPane, typeof __VLS_components.ElTabPane, typeof __VLS_components.elTabPane, ]} */ ;
// @ts-ignore
const __VLS_9 = __VLS_asFunctionalComponent(__VLS_8, new __VLS_8({
    label: "泡沫止盈阀",
    name: "bubble",
}));
const __VLS_10 = __VLS_9({
    label: "泡沫止盈阀",
    name: "bubble",
}, ...__VLS_functionalComponentArgsRest(__VLS_9));
__VLS_11.slots.default;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "valve-content" },
});
const __VLS_12 = {}.ElDescriptions;
/** @type {[typeof __VLS_components.ElDescriptions, typeof __VLS_components.elDescriptions, typeof __VLS_components.ElDescriptions, typeof __VLS_components.elDescriptions, ]} */ ;
// @ts-ignore
const __VLS_13 = __VLS_asFunctionalComponent(__VLS_12, new __VLS_12({
    title: "触发条件",
    column: (2),
    border: true,
}));
const __VLS_14 = __VLS_13({
    title: "触发条件",
    column: (2),
    border: true,
}, ...__VLS_functionalComponentArgsRest(__VLS_13));
__VLS_15.slots.default;
const __VLS_16 = {}.ElDescriptionsItem;
/** @type {[typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, ]} */ ;
// @ts-ignore
const __VLS_17 = __VLS_asFunctionalComponent(__VLS_16, new __VLS_16({
    label: "涨幅条件",
}));
const __VLS_18 = __VLS_17({
    label: "涨幅条件",
}, ...__VLS_functionalComponentArgsRest(__VLS_17));
__VLS_19.slots.default;
var __VLS_19;
const __VLS_20 = {}.ElDescriptionsItem;
/** @type {[typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, ]} */ ;
// @ts-ignore
const __VLS_21 = __VLS_asFunctionalComponent(__VLS_20, new __VLS_20({
    label: "估值条件",
}));
const __VLS_22 = __VLS_21({
    label: "估值条件",
}, ...__VLS_functionalComponentArgsRest(__VLS_21));
__VLS_23.slots.default;
var __VLS_23;
var __VLS_15;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ style: {} },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ style: {} },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
var __VLS_11;
const __VLS_24 = {}.ElTabPane;
/** @type {[typeof __VLS_components.ElTabPane, typeof __VLS_components.elTabPane, typeof __VLS_components.ElTabPane, typeof __VLS_components.elTabPane, ]} */ ;
// @ts-ignore
const __VLS_25 = __VLS_asFunctionalComponent(__VLS_24, new __VLS_24({
    label: "基本面止损阀",
    name: "fundamental",
}));
const __VLS_26 = __VLS_25({
    label: "基本面止损阀",
    name: "fundamental",
}, ...__VLS_functionalComponentArgsRest(__VLS_25));
__VLS_27.slots.default;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "valve-content" },
});
const __VLS_28 = {}.ElDescriptions;
/** @type {[typeof __VLS_components.ElDescriptions, typeof __VLS_components.elDescriptions, typeof __VLS_components.ElDescriptions, typeof __VLS_components.elDescriptions, ]} */ ;
// @ts-ignore
const __VLS_29 = __VLS_asFunctionalComponent(__VLS_28, new __VLS_28({
    title: "触发条件",
    column: (1),
    border: true,
}));
const __VLS_30 = __VLS_29({
    title: "触发条件",
    column: (1),
    border: true,
}, ...__VLS_functionalComponentArgsRest(__VLS_29));
__VLS_31.slots.default;
const __VLS_32 = {}.ElDescriptionsItem;
/** @type {[typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, ]} */ ;
// @ts-ignore
const __VLS_33 = __VLS_asFunctionalComponent(__VLS_32, new __VLS_32({
    label: "永久性损毁迹象",
}));
const __VLS_34 = __VLS_33({
    label: "永久性损毁迹象",
}, ...__VLS_functionalComponentArgsRest(__VLS_33));
__VLS_35.slots.default;
__VLS_asFunctionalElement(__VLS_intrinsicElements.br, __VLS_intrinsicElements.br)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.br, __VLS_intrinsicElements.br)({});
var __VLS_35;
var __VLS_31;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ style: {} },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
var __VLS_27;
const __VLS_36 = {}.ElTabPane;
/** @type {[typeof __VLS_components.ElTabPane, typeof __VLS_components.elTabPane, typeof __VLS_components.ElTabPane, typeof __VLS_components.elTabPane, ]} */ ;
// @ts-ignore
const __VLS_37 = __VLS_asFunctionalComponent(__VLS_36, new __VLS_36({
    label: "流动性减仓阀",
    name: "liquidity",
}));
const __VLS_38 = __VLS_37({
    label: "流动性减仓阀",
    name: "liquidity",
}, ...__VLS_functionalComponentArgsRest(__VLS_37));
__VLS_39.slots.default;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "valve-content" },
});
const __VLS_40 = {}.ElDescriptions;
/** @type {[typeof __VLS_components.ElDescriptions, typeof __VLS_components.elDescriptions, typeof __VLS_components.ElDescriptions, typeof __VLS_components.elDescriptions, ]} */ ;
// @ts-ignore
const __VLS_41 = __VLS_asFunctionalComponent(__VLS_40, new __VLS_40({
    title: "触发条件",
    column: (2),
    border: true,
}));
const __VLS_42 = __VLS_41({
    title: "触发条件",
    column: (2),
    border: true,
}, ...__VLS_functionalComponentArgsRest(__VLS_41));
__VLS_43.slots.default;
const __VLS_44 = {}.ElDescriptionsItem;
/** @type {[typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, ]} */ ;
// @ts-ignore
const __VLS_45 = __VLS_asFunctionalComponent(__VLS_44, new __VLS_44({
    label: "回撤条件",
}));
const __VLS_46 = __VLS_45({
    label: "回撤条件",
}, ...__VLS_functionalComponentArgsRest(__VLS_45));
__VLS_47.slots.default;
var __VLS_47;
const __VLS_48 = {}.ElDescriptionsItem;
/** @type {[typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, ]} */ ;
// @ts-ignore
const __VLS_49 = __VLS_asFunctionalComponent(__VLS_48, new __VLS_48({
    label: "市场条件",
}));
const __VLS_50 = __VLS_49({
    label: "市场条件",
}, ...__VLS_functionalComponentArgsRest(__VLS_49));
__VLS_51.slots.default;
var __VLS_51;
var __VLS_43;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ style: {} },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ style: {} },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.br, __VLS_intrinsicElements.br)({});
var __VLS_39;
var __VLS_7;
var __VLS_3;
const __VLS_52 = {}.ElRow;
/** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
// @ts-ignore
const __VLS_53 = __VLS_asFunctionalComponent(__VLS_52, new __VLS_52({
    gutter: (20),
    ...{ class: "risk-overview" },
}));
const __VLS_54 = __VLS_53({
    gutter: (20),
    ...{ class: "risk-overview" },
}, ...__VLS_functionalComponentArgsRest(__VLS_53));
__VLS_55.slots.default;
const __VLS_56 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_57 = __VLS_asFunctionalComponent(__VLS_56, new __VLS_56({
    span: (6),
}));
const __VLS_58 = __VLS_57({
    span: (6),
}, ...__VLS_functionalComponentArgsRest(__VLS_57));
__VLS_59.slots.default;
/** @type {[typeof RiskCard, ]} */ ;
// @ts-ignore
const __VLS_60 = __VLS_asFunctionalComponent(RiskCard, new RiskCard({
    value: (__VLS_ctx.highRiskCount),
    label: "高风险资产",
    type: "high-risk",
    icon: (__VLS_ctx.Warning),
}));
const __VLS_61 = __VLS_60({
    value: (__VLS_ctx.highRiskCount),
    label: "高风险资产",
    type: "high-risk",
    icon: (__VLS_ctx.Warning),
}, ...__VLS_functionalComponentArgsRest(__VLS_60));
var __VLS_59;
const __VLS_63 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_64 = __VLS_asFunctionalComponent(__VLS_63, new __VLS_63({
    span: (6),
}));
const __VLS_65 = __VLS_64({
    span: (6),
}, ...__VLS_functionalComponentArgsRest(__VLS_64));
__VLS_66.slots.default;
/** @type {[typeof RiskCard, ]} */ ;
// @ts-ignore
const __VLS_67 = __VLS_asFunctionalComponent(RiskCard, new RiskCard({
    value: (__VLS_ctx.mediumRiskCount),
    label: "中风险资产",
    type: "medium-risk",
    icon: (__VLS_ctx.InfoFilled),
}));
const __VLS_68 = __VLS_67({
    value: (__VLS_ctx.mediumRiskCount),
    label: "中风险资产",
    type: "medium-risk",
    icon: (__VLS_ctx.InfoFilled),
}, ...__VLS_functionalComponentArgsRest(__VLS_67));
var __VLS_66;
const __VLS_70 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_71 = __VLS_asFunctionalComponent(__VLS_70, new __VLS_70({
    span: (6),
}));
const __VLS_72 = __VLS_71({
    span: (6),
}, ...__VLS_functionalComponentArgsRest(__VLS_71));
__VLS_73.slots.default;
/** @type {[typeof RiskCard, ]} */ ;
// @ts-ignore
const __VLS_74 = __VLS_asFunctionalComponent(RiskCard, new RiskCard({
    value: (__VLS_ctx.lowRiskCount),
    label: "低风险资产",
    type: "low-risk",
    icon: (__VLS_ctx.SuccessFilled),
}));
const __VLS_75 = __VLS_74({
    value: (__VLS_ctx.lowRiskCount),
    label: "低风险资产",
    type: "low-risk",
    icon: (__VLS_ctx.SuccessFilled),
}, ...__VLS_functionalComponentArgsRest(__VLS_74));
var __VLS_73;
const __VLS_77 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_78 = __VLS_asFunctionalComponent(__VLS_77, new __VLS_77({
    span: (6),
}));
const __VLS_79 = __VLS_78({
    span: (6),
}, ...__VLS_functionalComponentArgsRest(__VLS_78));
__VLS_80.slots.default;
/** @type {[typeof RiskCard, ]} */ ;
// @ts-ignore
const __VLS_81 = __VLS_asFunctionalComponent(RiskCard, new RiskCard({
    value: (__VLS_ctx.totalRiskEvents),
    label: "风险事件总数",
    type: "total-risk",
    icon: (__VLS_ctx.TrendCharts),
}));
const __VLS_82 = __VLS_81({
    value: (__VLS_ctx.totalRiskEvents),
    label: "风险事件总数",
    type: "total-risk",
    icon: (__VLS_ctx.TrendCharts),
}, ...__VLS_functionalComponentArgsRest(__VLS_81));
var __VLS_80;
var __VLS_55;
const __VLS_84 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_85 = __VLS_asFunctionalComponent(__VLS_84, new __VLS_84({
    header: "多层次风控法典",
    ...{ class: "multi-level-risk-control" },
}));
const __VLS_86 = __VLS_85({
    header: "多层次风控法典",
    ...{ class: "multi-level-risk-control" },
}, ...__VLS_functionalComponentArgsRest(__VLS_85));
__VLS_87.slots.default;
const __VLS_88 = {}.ElRow;
/** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
// @ts-ignore
const __VLS_89 = __VLS_asFunctionalComponent(__VLS_88, new __VLS_88({
    gutter: (20),
    ...{ class: "drawdown-warning" },
}));
const __VLS_90 = __VLS_89({
    gutter: (20),
    ...{ class: "drawdown-warning" },
}, ...__VLS_functionalComponentArgsRest(__VLS_89));
__VLS_91.slots.default;
const __VLS_92 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_93 = __VLS_asFunctionalComponent(__VLS_92, new __VLS_92({
    span: (8),
}));
const __VLS_94 = __VLS_93({
    span: (8),
}, ...__VLS_functionalComponentArgsRest(__VLS_93));
__VLS_95.slots.default;
const __VLS_96 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_97 = __VLS_asFunctionalComponent(__VLS_96, new __VLS_96({
    shadow: "hover",
}));
const __VLS_98 = __VLS_97({
    shadow: "hover",
}, ...__VLS_functionalComponentArgsRest(__VLS_97));
__VLS_99.slots.default;
{
    const { header: __VLS_thisSlot } = __VLS_99.slots;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ style: {} },
    });
}
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "drawdown-content" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "drawdown-value" },
    ...{ class: (__VLS_ctx.getDrawdownClass(__VLS_ctx.portfolioDrawdown)) },
});
((__VLS_ctx.portfolioDrawdown * 100).toFixed(1));
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "drawdown-label" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "drawdown-status" },
    ...{ class: (__VLS_ctx.getDrawdownStatusClass(__VLS_ctx.portfolioDrawdown)) },
});
(__VLS_ctx.getDrawdownStatus(__VLS_ctx.portfolioDrawdown));
var __VLS_99;
var __VLS_95;
const __VLS_100 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_101 = __VLS_asFunctionalComponent(__VLS_100, new __VLS_100({
    span: (16),
}));
const __VLS_102 = __VLS_101({
    span: (16),
}, ...__VLS_functionalComponentArgsRest(__VLS_101));
__VLS_103.slots.default;
const __VLS_104 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_105 = __VLS_asFunctionalComponent(__VLS_104, new __VLS_104({
    shadow: "hover",
}));
const __VLS_106 = __VLS_105({
    shadow: "hover",
}, ...__VLS_functionalComponentArgsRest(__VLS_105));
__VLS_107.slots.default;
{
    const { header: __VLS_thisSlot } = __VLS_107.slots;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ style: {} },
    });
}
const __VLS_108 = {}.ElTable;
/** @type {[typeof __VLS_components.ElTable, typeof __VLS_components.elTable, typeof __VLS_components.ElTable, typeof __VLS_components.elTable, ]} */ ;
// @ts-ignore
const __VLS_109 = __VLS_asFunctionalComponent(__VLS_108, new __VLS_108({
    data: (__VLS_ctx.drawdownRules),
    size: "small",
}));
const __VLS_110 = __VLS_109({
    data: (__VLS_ctx.drawdownRules),
    size: "small",
}, ...__VLS_functionalComponentArgsRest(__VLS_109));
__VLS_111.slots.default;
const __VLS_112 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_113 = __VLS_asFunctionalComponent(__VLS_112, new __VLS_112({
    prop: "level",
    label: "警戒级别",
    width: "100",
}));
const __VLS_114 = __VLS_113({
    prop: "level",
    label: "警戒级别",
    width: "100",
}, ...__VLS_functionalComponentArgsRest(__VLS_113));
__VLS_115.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_115.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_116 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_117 = __VLS_asFunctionalComponent(__VLS_116, new __VLS_116({
        type: (row.tagType),
        size: "small",
    }));
    const __VLS_118 = __VLS_117({
        type: (row.tagType),
        size: "small",
    }, ...__VLS_functionalComponentArgsRest(__VLS_117));
    __VLS_119.slots.default;
    (row.level);
    var __VLS_119;
}
var __VLS_115;
const __VLS_120 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_121 = __VLS_asFunctionalComponent(__VLS_120, new __VLS_120({
    prop: "threshold",
    label: "回撤幅度",
    width: "100",
}));
const __VLS_122 = __VLS_121({
    prop: "threshold",
    label: "回撤幅度",
    width: "100",
}, ...__VLS_functionalComponentArgsRest(__VLS_121));
const __VLS_124 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_125 = __VLS_asFunctionalComponent(__VLS_124, new __VLS_124({
    prop: "action",
    label: "规定动作",
}));
const __VLS_126 = __VLS_125({
    prop: "action",
    label: "规定动作",
}, ...__VLS_functionalComponentArgsRest(__VLS_125));
const __VLS_128 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_129 = __VLS_asFunctionalComponent(__VLS_128, new __VLS_128({
    label: "当前状态",
    width: "100",
}));
const __VLS_130 = __VLS_129({
    label: "当前状态",
    width: "100",
}, ...__VLS_functionalComponentArgsRest(__VLS_129));
__VLS_131.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_131.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    if (__VLS_ctx.portfolioDrawdown > row.thresholdValue) {
        const __VLS_132 = {}.ElTag;
        /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
        // @ts-ignore
        const __VLS_133 = __VLS_asFunctionalComponent(__VLS_132, new __VLS_132({
            type: "danger",
            size: "small",
        }));
        const __VLS_134 = __VLS_133({
            type: "danger",
            size: "small",
        }, ...__VLS_functionalComponentArgsRest(__VLS_133));
        __VLS_135.slots.default;
        var __VLS_135;
    }
    else {
        const __VLS_136 = {}.ElTag;
        /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
        // @ts-ignore
        const __VLS_137 = __VLS_asFunctionalComponent(__VLS_136, new __VLS_136({
            type: "success",
            size: "small",
        }));
        const __VLS_138 = __VLS_137({
            type: "success",
            size: "small",
        }, ...__VLS_functionalComponentArgsRest(__VLS_137));
        __VLS_139.slots.default;
        var __VLS_139;
    }
}
var __VLS_131;
var __VLS_111;
var __VLS_107;
var __VLS_103;
var __VLS_91;
const __VLS_140 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_141 = __VLS_asFunctionalComponent(__VLS_140, new __VLS_140({
    header: "极端情况安全阀",
    ...{ class: "safety-valves" },
    ...{ style: {} },
}));
const __VLS_142 = __VLS_141({
    header: "极端情况安全阀",
    ...{ class: "safety-valves" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_141));
__VLS_143.slots.default;
const __VLS_144 = {}.ElRow;
/** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
// @ts-ignore
const __VLS_145 = __VLS_asFunctionalComponent(__VLS_144, new __VLS_144({
    gutter: (20),
}));
const __VLS_146 = __VLS_145({
    gutter: (20),
}, ...__VLS_functionalComponentArgsRest(__VLS_145));
__VLS_147.slots.default;
const __VLS_148 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_149 = __VLS_asFunctionalComponent(__VLS_148, new __VLS_148({
    span: (8),
}));
const __VLS_150 = __VLS_149({
    span: (8),
}, ...__VLS_functionalComponentArgsRest(__VLS_149));
__VLS_151.slots.default;
/** @type {[typeof ValveCard, ]} */ ;
// @ts-ignore
const __VLS_152 = __VLS_asFunctionalComponent(ValveCard, new ValveCard({
    ...{ 'onExecute': {} },
    title: "泡沫止盈阀",
    conditions: (['涨幅 > 80%（自上次年度再平衡）', 'PE-TTM分位数 > 历史90%']),
    action: "阶梯式止盈：权重降至目标75%",
    triggered: (__VLS_ctx.bubbleValveTriggered),
    buttonText: "执行止盈",
}));
const __VLS_153 = __VLS_152({
    ...{ 'onExecute': {} },
    title: "泡沫止盈阀",
    conditions: (['涨幅 > 80%（自上次年度再平衡）', 'PE-TTM分位数 > 历史90%']),
    action: "阶梯式止盈：权重降至目标75%",
    triggered: (__VLS_ctx.bubbleValveTriggered),
    buttonText: "执行止盈",
}, ...__VLS_functionalComponentArgsRest(__VLS_152));
let __VLS_155;
let __VLS_156;
let __VLS_157;
const __VLS_158 = {
    onExecute: (__VLS_ctx.executeBubbleValve)
};
var __VLS_154;
var __VLS_151;
const __VLS_159 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_160 = __VLS_asFunctionalComponent(__VLS_159, new __VLS_159({
    span: (8),
}));
const __VLS_161 = __VLS_160({
    span: (8),
}, ...__VLS_functionalComponentArgsRest(__VLS_160));
__VLS_162.slots.default;
/** @type {[typeof ValveCard, ]} */ ;
// @ts-ignore
const __VLS_163 = __VLS_asFunctionalComponent(ValveCard, new ValveCard({
    ...{ 'onExecute': {} },
    title: "基本面止损阀",
    conditions: (['地缘政治/退市风险', '指数编制规则重大变更', '基金规模持续萎缩']),
    action: "无条件置换：清空持仓",
    triggered: (__VLS_ctx.fundamentalValveTriggered),
    buttonText: "执行止损",
}));
const __VLS_164 = __VLS_163({
    ...{ 'onExecute': {} },
    title: "基本面止损阀",
    conditions: (['地缘政治/退市风险', '指数编制规则重大变更', '基金规模持续萎缩']),
    action: "无条件置换：清空持仓",
    triggered: (__VLS_ctx.fundamentalValveTriggered),
    buttonText: "执行止损",
}, ...__VLS_functionalComponentArgsRest(__VLS_163));
let __VLS_166;
let __VLS_167;
let __VLS_168;
const __VLS_169 = {
    onExecute: (__VLS_ctx.executeFundamentalValve)
};
var __VLS_165;
var __VLS_162;
const __VLS_170 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_171 = __VLS_asFunctionalComponent(__VLS_170, new __VLS_170({
    span: (8),
}));
const __VLS_172 = __VLS_171({
    span: (8),
}, ...__VLS_functionalComponentArgsRest(__VLS_171));
__VLS_173.slots.default;
/** @type {[typeof ValveCard, ]} */ ;
// @ts-ignore
const __VLS_174 = __VLS_asFunctionalComponent(ValveCard, new ValveCard({
    ...{ 'onExecute': {} },
    title: "流动性减仓阀",
    conditions: (['回撤 > 40%', '半数ETF成交量持续低迷']),
    action: "战略性减仓：权益仓位90%→70%",
    triggered: (__VLS_ctx.liquidityValveTriggered),
    buttonText: "执行减仓",
}));
const __VLS_175 = __VLS_174({
    ...{ 'onExecute': {} },
    title: "流动性减仓阀",
    conditions: (['回撤 > 40%', '半数ETF成交量持续低迷']),
    action: "战略性减仓：权益仓位90%→70%",
    triggered: (__VLS_ctx.liquidityValveTriggered),
    buttonText: "执行减仓",
}, ...__VLS_functionalComponentArgsRest(__VLS_174));
let __VLS_177;
let __VLS_178;
let __VLS_179;
const __VLS_180 = {
    onExecute: (__VLS_ctx.executeLiquidityValve)
};
var __VLS_176;
var __VLS_173;
var __VLS_147;
var __VLS_143;
const __VLS_181 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_182 = __VLS_asFunctionalComponent(__VLS_181, new __VLS_181({
    header: "定投纪律与返场机制",
    ...{ class: "investment-discipline" },
    ...{ style: {} },
}));
const __VLS_183 = __VLS_182({
    header: "定投纪律与返场机制",
    ...{ class: "investment-discipline" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_182));
__VLS_184.slots.default;
const __VLS_185 = {}.ElRow;
/** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
// @ts-ignore
const __VLS_186 = __VLS_asFunctionalComponent(__VLS_185, new __VLS_185({
    gutter: (20),
}));
const __VLS_187 = __VLS_186({
    gutter: (20),
}, ...__VLS_functionalComponentArgsRest(__VLS_186));
__VLS_188.slots.default;
const __VLS_189 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_190 = __VLS_asFunctionalComponent(__VLS_189, new __VLS_189({
    span: (12),
}));
const __VLS_191 = __VLS_190({
    span: (12),
}, ...__VLS_functionalComponentArgsRest(__VLS_190));
__VLS_192.slots.default;
const __VLS_193 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_194 = __VLS_asFunctionalComponent(__VLS_193, new __VLS_193({
    shadow: "hover",
}));
const __VLS_195 = __VLS_194({
    shadow: "hover",
}, ...__VLS_functionalComponentArgsRest(__VLS_194));
__VLS_196.slots.default;
{
    const { header: __VLS_thisSlot } = __VLS_196.slots;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ style: {} },
    });
}
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "discipline-content" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.ul, __VLS_intrinsicElements.ul)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
if (__VLS_ctx.smartInvestmentTriggered) {
    const __VLS_197 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_198 = __VLS_asFunctionalComponent(__VLS_197, new __VLS_197({
        type: "warning",
    }));
    const __VLS_199 = __VLS_198({
        type: "warning",
    }, ...__VLS_functionalComponentArgsRest(__VLS_198));
    __VLS_200.slots.default;
    var __VLS_200;
}
var __VLS_196;
var __VLS_192;
const __VLS_201 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_202 = __VLS_asFunctionalComponent(__VLS_201, new __VLS_201({
    span: (12),
}));
const __VLS_203 = __VLS_202({
    span: (12),
}, ...__VLS_functionalComponentArgsRest(__VLS_202));
__VLS_204.slots.default;
const __VLS_205 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_206 = __VLS_asFunctionalComponent(__VLS_205, new __VLS_205({
    shadow: "hover",
}));
const __VLS_207 = __VLS_206({
    shadow: "hover",
}, ...__VLS_functionalComponentArgsRest(__VLS_206));
__VLS_208.slots.default;
{
    const { header: __VLS_thisSlot } = __VLS_208.slots;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ style: {} },
    });
}
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "return-mechanism" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
if (__VLS_ctx.canReturnToMarket) {
    const __VLS_209 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_210 = __VLS_asFunctionalComponent(__VLS_209, new __VLS_209({
        ...{ 'onClick': {} },
        type: "success",
        size: "small",
    }));
    const __VLS_211 = __VLS_210({
        ...{ 'onClick': {} },
        type: "success",
        size: "small",
    }, ...__VLS_functionalComponentArgsRest(__VLS_210));
    let __VLS_213;
    let __VLS_214;
    let __VLS_215;
    const __VLS_216 = {
        onClick: (__VLS_ctx.executeReturnToMarket)
    };
    __VLS_212.slots.default;
    var __VLS_212;
}
var __VLS_208;
var __VLS_204;
var __VLS_188;
var __VLS_184;
var __VLS_87;
const __VLS_217 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_218 = __VLS_asFunctionalComponent(__VLS_217, new __VLS_217({
    header: "极度风险控制",
    ...{ class: "extreme-risk-control" },
}));
const __VLS_219 = __VLS_218({
    header: "极度风险控制",
    ...{ class: "extreme-risk-control" },
}, ...__VLS_functionalComponentArgsRest(__VLS_218));
__VLS_220.slots.default;
if (__VLS_ctx.hasThresholdBreach) {
    const __VLS_221 = {}.ElAlert;
    /** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
    // @ts-ignore
    const __VLS_222 = __VLS_asFunctionalComponent(__VLS_221, new __VLS_221({
        title: "⚠️ 紧急风险警报：检测到资产权重突破容忍区间",
        type: "error",
        description: (`${__VLS_ctx.thresholdBreachCount}个资产超出容忍区间，建议立即执行阈值再平衡`),
        showIcon: true,
        closable: (false),
    }));
    const __VLS_223 = __VLS_222({
        title: "⚠️ 紧急风险警报：检测到资产权重突破容忍区间",
        type: "error",
        description: (`${__VLS_ctx.thresholdBreachCount}个资产超出容忍区间，建议立即执行阈值再平衡`),
        showIcon: true,
        closable: (false),
    }, ...__VLS_functionalComponentArgsRest(__VLS_222));
}
if (__VLS_ctx.hasThresholdBreach) {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "emergency-actions" },
    });
    const __VLS_225 = {}.ElRow;
    /** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
    // @ts-ignore
    const __VLS_226 = __VLS_asFunctionalComponent(__VLS_225, new __VLS_225({
        gutter: (20),
    }));
    const __VLS_227 = __VLS_226({
        gutter: (20),
    }, ...__VLS_functionalComponentArgsRest(__VLS_226));
    __VLS_228.slots.default;
    const __VLS_229 = {}.ElCol;
    /** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
    // @ts-ignore
    const __VLS_230 = __VLS_asFunctionalComponent(__VLS_229, new __VLS_229({
        span: (12),
    }));
    const __VLS_231 = __VLS_230({
        span: (12),
    }, ...__VLS_functionalComponentArgsRest(__VLS_230));
    __VLS_232.slots.default;
    const __VLS_233 = {}.ElCard;
    /** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
    // @ts-ignore
    const __VLS_234 = __VLS_asFunctionalComponent(__VLS_233, new __VLS_233({
        shadow: "hover",
    }));
    const __VLS_235 = __VLS_234({
        shadow: "hover",
    }, ...__VLS_functionalComponentArgsRest(__VLS_234));
    __VLS_236.slots.default;
    {
        const { header: __VLS_thisSlot } = __VLS_236.slots;
        __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
            ...{ style: {} },
        });
    }
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ style: {} },
    });
    const __VLS_237 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_238 = __VLS_asFunctionalComponent(__VLS_237, new __VLS_237({
        ...{ 'onClick': {} },
        type: "danger",
        size: "large",
    }));
    const __VLS_239 = __VLS_238({
        ...{ 'onClick': {} },
        type: "danger",
        size: "large",
    }, ...__VLS_functionalComponentArgsRest(__VLS_238));
    let __VLS_241;
    let __VLS_242;
    let __VLS_243;
    const __VLS_244 = {
        onClick: (__VLS_ctx.executeThresholdRebalance)
    };
    __VLS_240.slots.default;
    const __VLS_245 = {}.ElIcon;
    /** @type {[typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, ]} */ ;
    // @ts-ignore
    const __VLS_246 = __VLS_asFunctionalComponent(__VLS_245, new __VLS_245({}));
    const __VLS_247 = __VLS_246({}, ...__VLS_functionalComponentArgsRest(__VLS_246));
    __VLS_248.slots.default;
    const __VLS_249 = {}.Warning;
    /** @type {[typeof __VLS_components.Warning, ]} */ ;
    // @ts-ignore
    const __VLS_250 = __VLS_asFunctionalComponent(__VLS_249, new __VLS_249({}));
    const __VLS_251 = __VLS_250({}, ...__VLS_functionalComponentArgsRest(__VLS_250));
    var __VLS_248;
    var __VLS_240;
    var __VLS_236;
    var __VLS_232;
    const __VLS_253 = {}.ElCol;
    /** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
    // @ts-ignore
    const __VLS_254 = __VLS_asFunctionalComponent(__VLS_253, new __VLS_253({
        span: (12),
    }));
    const __VLS_255 = __VLS_254({
        span: (12),
    }, ...__VLS_functionalComponentArgsRest(__VLS_254));
    __VLS_256.slots.default;
    const __VLS_257 = {}.ElCard;
    /** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
    // @ts-ignore
    const __VLS_258 = __VLS_asFunctionalComponent(__VLS_257, new __VLS_257({
        shadow: "hover",
    }));
    const __VLS_259 = __VLS_258({
        shadow: "hover",
    }, ...__VLS_functionalComponentArgsRest(__VLS_258));
    __VLS_260.slots.default;
    {
        const { header: __VLS_thisSlot } = __VLS_260.slots;
        __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
            ...{ style: {} },
        });
    }
    const __VLS_261 = {}.ElTable;
    /** @type {[typeof __VLS_components.ElTable, typeof __VLS_components.elTable, typeof __VLS_components.ElTable, typeof __VLS_components.elTable, ]} */ ;
    // @ts-ignore
    const __VLS_262 = __VLS_asFunctionalComponent(__VLS_261, new __VLS_261({
        data: (__VLS_ctx.thresholdBreachAssets),
        size: "small",
    }));
    const __VLS_263 = __VLS_262({
        data: (__VLS_ctx.thresholdBreachAssets),
        size: "small",
    }, ...__VLS_functionalComponentArgsRest(__VLS_262));
    __VLS_264.slots.default;
    const __VLS_265 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_266 = __VLS_asFunctionalComponent(__VLS_265, new __VLS_265({
        prop: "etfName",
        label: "风险资产",
    }));
    const __VLS_267 = __VLS_266({
        prop: "etfName",
        label: "风险资产",
    }, ...__VLS_functionalComponentArgsRest(__VLS_266));
    const __VLS_269 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_270 = __VLS_asFunctionalComponent(__VLS_269, new __VLS_269({
        label: "当前权重",
    }));
    const __VLS_271 = __VLS_270({
        label: "当前权重",
    }, ...__VLS_functionalComponentArgsRest(__VLS_270));
    __VLS_272.slots.default;
    {
        const { default: __VLS_thisSlot } = __VLS_272.slots;
        const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
        __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
            ...{ style: {} },
        });
        ((row.currentWeight * 100).toFixed(1));
    }
    var __VLS_272;
    const __VLS_273 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_274 = __VLS_asFunctionalComponent(__VLS_273, new __VLS_273({
        label: "容忍区间",
    }));
    const __VLS_275 = __VLS_274({
        label: "容忍区间",
    }, ...__VLS_functionalComponentArgsRest(__VLS_274));
    __VLS_276.slots.default;
    {
        const { default: __VLS_thisSlot } = __VLS_276.slots;
        const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
        ((row.minWeight * 100).toFixed(1));
        ((row.maxWeight * 100).toFixed(1));
    }
    var __VLS_276;
    const __VLS_277 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_278 = __VLS_asFunctionalComponent(__VLS_277, new __VLS_277({
        label: "偏离程度",
    }));
    const __VLS_279 = __VLS_278({
        label: "偏离程度",
    }, ...__VLS_functionalComponentArgsRest(__VLS_278));
    __VLS_280.slots.default;
    {
        const { default: __VLS_thisSlot } = __VLS_280.slots;
        const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
        __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
            ...{ style: {} },
        });
        ((Math.abs(row.deviation) * 100).toFixed(1));
    }
    var __VLS_280;
    var __VLS_264;
    var __VLS_260;
    var __VLS_256;
    var __VLS_228;
}
else {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "safe-status" },
    });
    const __VLS_281 = {}.ElResult;
    /** @type {[typeof __VLS_components.ElResult, typeof __VLS_components.elResult, typeof __VLS_components.ElResult, typeof __VLS_components.elResult, ]} */ ;
    // @ts-ignore
    const __VLS_282 = __VLS_asFunctionalComponent(__VLS_281, new __VLS_281({
        icon: "success",
        title: "组合状态安全",
        subTitle: "所有资产权重均在容忍区间内",
    }));
    const __VLS_283 = __VLS_282({
        icon: "success",
        title: "组合状态安全",
        subTitle: "所有资产权重均在容忍区间内",
    }, ...__VLS_functionalComponentArgsRest(__VLS_282));
    __VLS_284.slots.default;
    {
        const { extra: __VLS_thisSlot } = __VLS_284.slots;
        const __VLS_285 = {}.ElButton;
        /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
        // @ts-ignore
        const __VLS_286 = __VLS_asFunctionalComponent(__VLS_285, new __VLS_285({
            ...{ 'onClick': {} },
            type: "primary",
        }));
        const __VLS_287 = __VLS_286({
            ...{ 'onClick': {} },
            type: "primary",
        }, ...__VLS_functionalComponentArgsRest(__VLS_286));
        let __VLS_289;
        let __VLS_290;
        let __VLS_291;
        const __VLS_292 = {
            onClick: (__VLS_ctx.refreshRiskStatus)
        };
        __VLS_288.slots.default;
        var __VLS_288;
    }
    var __VLS_284;
}
var __VLS_220;
const __VLS_293 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_294 = __VLS_asFunctionalComponent(__VLS_293, new __VLS_293({
    header: "权重偏离监控",
    ...{ class: "deviation-monitor" },
}));
const __VLS_295 = __VLS_294({
    header: "权重偏离监控",
    ...{ class: "deviation-monitor" },
}, ...__VLS_functionalComponentArgsRest(__VLS_294));
__VLS_296.slots.default;
/** @type {[typeof DeviationTable, ]} */ ;
// @ts-ignore
const __VLS_297 = __VLS_asFunctionalComponent(DeviationTable, new DeviationTable({
    ...{ 'onRebalance': {} },
    data: (__VLS_ctx.deviationData),
}));
const __VLS_298 = __VLS_297({
    ...{ 'onRebalance': {} },
    data: (__VLS_ctx.deviationData),
}, ...__VLS_functionalComponentArgsRest(__VLS_297));
let __VLS_300;
let __VLS_301;
let __VLS_302;
const __VLS_303 = {
    onRebalance: (__VLS_ctx.handleRebalance)
};
var __VLS_299;
var __VLS_296;
const __VLS_304 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_305 = __VLS_asFunctionalComponent(__VLS_304, new __VLS_304({
    header: "风险警报",
    ...{ class: "risk-alerts" },
}));
const __VLS_306 = __VLS_305({
    header: "风险警报",
    ...{ class: "risk-alerts" },
}, ...__VLS_functionalComponentArgsRest(__VLS_305));
__VLS_307.slots.default;
/** @type {[typeof AlertTimeline, ]} */ ;
// @ts-ignore
const __VLS_308 = __VLS_asFunctionalComponent(AlertTimeline, new AlertTimeline({
    ...{ 'onView': {} },
    ...{ 'onMarkRead': {} },
    alerts: (__VLS_ctx.riskAlerts),
}));
const __VLS_309 = __VLS_308({
    ...{ 'onView': {} },
    ...{ 'onMarkRead': {} },
    alerts: (__VLS_ctx.riskAlerts),
}, ...__VLS_functionalComponentArgsRest(__VLS_308));
let __VLS_311;
let __VLS_312;
let __VLS_313;
const __VLS_314 = {
    onView: (__VLS_ctx.handleAlertAction)
};
const __VLS_315 = {
    onMarkRead: (__VLS_ctx.markAsRead)
};
var __VLS_310;
var __VLS_307;
const __VLS_316 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_317 = __VLS_asFunctionalComponent(__VLS_316, new __VLS_316({
    header: "操作审计日志",
    ...{ class: "audit-log" },
}));
const __VLS_318 = __VLS_317({
    header: "操作审计日志",
    ...{ class: "audit-log" },
}, ...__VLS_functionalComponentArgsRest(__VLS_317));
__VLS_319.slots.default;
const __VLS_320 = {}.ElTable;
/** @type {[typeof __VLS_components.ElTable, typeof __VLS_components.elTable, typeof __VLS_components.ElTable, typeof __VLS_components.elTable, ]} */ ;
// @ts-ignore
const __VLS_321 = __VLS_asFunctionalComponent(__VLS_320, new __VLS_320({
    data: (__VLS_ctx.auditLogs),
    ...{ style: {} },
}));
const __VLS_322 = __VLS_321({
    data: (__VLS_ctx.auditLogs),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_321));
__VLS_323.slots.default;
const __VLS_324 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_325 = __VLS_asFunctionalComponent(__VLS_324, new __VLS_324({
    prop: "timestamp",
    label: "时间",
    width: "180",
}));
const __VLS_326 = __VLS_325({
    prop: "timestamp",
    label: "时间",
    width: "180",
}, ...__VLS_functionalComponentArgsRest(__VLS_325));
const __VLS_328 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_329 = __VLS_asFunctionalComponent(__VLS_328, new __VLS_328({
    prop: "operation",
    label: "操作类型",
    width: "120",
}));
const __VLS_330 = __VLS_329({
    prop: "operation",
    label: "操作类型",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_329));
const __VLS_332 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_333 = __VLS_asFunctionalComponent(__VLS_332, new __VLS_332({
    prop: "user",
    label: "操作人",
    width: "100",
}));
const __VLS_334 = __VLS_333({
    prop: "user",
    label: "操作人",
    width: "100",
}, ...__VLS_functionalComponentArgsRest(__VLS_333));
const __VLS_336 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_337 = __VLS_asFunctionalComponent(__VLS_336, new __VLS_336({
    prop: "details",
    label: "操作详情",
}));
const __VLS_338 = __VLS_337({
    prop: "details",
    label: "操作详情",
}, ...__VLS_functionalComponentArgsRest(__VLS_337));
const __VLS_340 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_341 = __VLS_asFunctionalComponent(__VLS_340, new __VLS_340({
    prop: "status",
    label: "状态",
    width: "100",
}));
const __VLS_342 = __VLS_341({
    prop: "status",
    label: "状态",
    width: "100",
}, ...__VLS_functionalComponentArgsRest(__VLS_341));
__VLS_343.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_343.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_344 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_345 = __VLS_asFunctionalComponent(__VLS_344, new __VLS_344({
        type: (row.status === '成功' ? 'success' : 'danger'),
        size: "small",
    }));
    const __VLS_346 = __VLS_345({
        type: (row.status === '成功' ? 'success' : 'danger'),
        size: "small",
    }, ...__VLS_functionalComponentArgsRest(__VLS_345));
    __VLS_347.slots.default;
    (row.status);
    var __VLS_347;
}
var __VLS_343;
const __VLS_348 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_349 = __VLS_asFunctionalComponent(__VLS_348, new __VLS_348({
    label: "操作",
    width: "120",
}));
const __VLS_350 = __VLS_349({
    label: "操作",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_349));
__VLS_351.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_351.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_352 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_353 = __VLS_asFunctionalComponent(__VLS_352, new __VLS_352({
        ...{ 'onClick': {} },
        link: true,
    }));
    const __VLS_354 = __VLS_353({
        ...{ 'onClick': {} },
        link: true,
    }, ...__VLS_functionalComponentArgsRest(__VLS_353));
    let __VLS_356;
    let __VLS_357;
    let __VLS_358;
    const __VLS_359 = {
        onClick: (...[$event]) => {
            __VLS_ctx.viewAuditDetails(row);
        }
    };
    __VLS_355.slots.default;
    var __VLS_355;
}
var __VLS_351;
var __VLS_323;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "pagination-container" },
});
const __VLS_360 = {}.ElPagination;
/** @type {[typeof __VLS_components.ElPagination, typeof __VLS_components.elPagination, ]} */ ;
// @ts-ignore
const __VLS_361 = __VLS_asFunctionalComponent(__VLS_360, new __VLS_360({
    ...{ 'onSizeChange': {} },
    ...{ 'onCurrentChange': {} },
    currentPage: (__VLS_ctx.currentPage),
    pageSize: (__VLS_ctx.pageSize),
    total: (__VLS_ctx.totalAuditLogs),
    layout: "total, sizes, prev, pager, next, jumper",
}));
const __VLS_362 = __VLS_361({
    ...{ 'onSizeChange': {} },
    ...{ 'onCurrentChange': {} },
    currentPage: (__VLS_ctx.currentPage),
    pageSize: (__VLS_ctx.pageSize),
    total: (__VLS_ctx.totalAuditLogs),
    layout: "total, sizes, prev, pager, next, jumper",
}, ...__VLS_functionalComponentArgsRest(__VLS_361));
let __VLS_364;
let __VLS_365;
let __VLS_366;
const __VLS_367 = {
    onSizeChange: (__VLS_ctx.handleSizeChange)
};
const __VLS_368 = {
    onCurrentChange: (__VLS_ctx.handleCurrentChange)
};
var __VLS_363;
var __VLS_319;
/** @type {__VLS_StyleScopedClasses['risk-monitoring']} */ ;
/** @type {__VLS_StyleScopedClasses['safety-valves-card']} */ ;
/** @type {__VLS_StyleScopedClasses['valve-content']} */ ;
/** @type {__VLS_StyleScopedClasses['valve-content']} */ ;
/** @type {__VLS_StyleScopedClasses['valve-content']} */ ;
/** @type {__VLS_StyleScopedClasses['risk-overview']} */ ;
/** @type {__VLS_StyleScopedClasses['multi-level-risk-control']} */ ;
/** @type {__VLS_StyleScopedClasses['drawdown-warning']} */ ;
/** @type {__VLS_StyleScopedClasses['drawdown-content']} */ ;
/** @type {__VLS_StyleScopedClasses['drawdown-value']} */ ;
/** @type {__VLS_StyleScopedClasses['drawdown-label']} */ ;
/** @type {__VLS_StyleScopedClasses['drawdown-status']} */ ;
/** @type {__VLS_StyleScopedClasses['safety-valves']} */ ;
/** @type {__VLS_StyleScopedClasses['investment-discipline']} */ ;
/** @type {__VLS_StyleScopedClasses['discipline-content']} */ ;
/** @type {__VLS_StyleScopedClasses['return-mechanism']} */ ;
/** @type {__VLS_StyleScopedClasses['extreme-risk-control']} */ ;
/** @type {__VLS_StyleScopedClasses['emergency-actions']} */ ;
/** @type {__VLS_StyleScopedClasses['safe-status']} */ ;
/** @type {__VLS_StyleScopedClasses['deviation-monitor']} */ ;
/** @type {__VLS_StyleScopedClasses['risk-alerts']} */ ;
/** @type {__VLS_StyleScopedClasses['audit-log']} */ ;
/** @type {__VLS_StyleScopedClasses['pagination-container']} */ ;
var __VLS_dollars;
const __VLS_self = (await import('vue')).defineComponent({
    setup() {
        return {
            Warning: Warning,
            InfoFilled: InfoFilled,
            SuccessFilled: SuccessFilled,
            TrendCharts: TrendCharts,
            RiskCard: RiskCard,
            ValveCard: ValveCard,
            DeviationTable: DeviationTable,
            AlertTimeline: AlertTimeline,
            activeValveTab: activeValveTab,
            portfolioDrawdown: portfolioDrawdown,
            drawdownRules: drawdownRules,
            bubbleValveTriggered: bubbleValveTriggered,
            fundamentalValveTriggered: fundamentalValveTriggered,
            liquidityValveTriggered: liquidityValveTriggered,
            smartInvestmentTriggered: smartInvestmentTriggered,
            canReturnToMarket: canReturnToMarket,
            getDrawdownClass: getDrawdownClass,
            getDrawdownStatus: getDrawdownStatus,
            getDrawdownStatusClass: getDrawdownStatusClass,
            executeBubbleValve: executeBubbleValve,
            executeFundamentalValve: executeFundamentalValve,
            executeLiquidityValve: executeLiquidityValve,
            executeReturnToMarket: executeReturnToMarket,
            hasThresholdBreach: hasThresholdBreach,
            thresholdBreachCount: thresholdBreachCount,
            thresholdBreachAssets: thresholdBreachAssets,
            executeThresholdRebalance: executeThresholdRebalance,
            refreshRiskStatus: refreshRiskStatus,
            deviationData: deviationData,
            riskAlerts: riskAlerts,
            auditLogs: auditLogs,
            currentPage: currentPage,
            pageSize: pageSize,
            totalAuditLogs: totalAuditLogs,
            highRiskCount: highRiskCount,
            mediumRiskCount: mediumRiskCount,
            lowRiskCount: lowRiskCount,
            totalRiskEvents: totalRiskEvents,
            handleRebalance: handleRebalance,
            handleAlertAction: handleAlertAction,
            markAsRead: markAsRead,
            viewAuditDetails: viewAuditDetails,
            handleSizeChange: handleSizeChange,
            handleCurrentChange: handleCurrentChange,
        };
    },
});
export default (await import('vue')).defineComponent({
    setup() {
        return {};
    },
});
; /* PartiallyEnd: #4569/main.vue */
