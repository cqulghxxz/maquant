import { ref, computed, onMounted } from 'vue';
import { ElMessage, ElMessageBox } from 'element-plus';
import { Warning, Calendar, Star } from '@element-plus/icons-vue';
import { usePortfolioStore } from '../stores/portfolio';
import { use } from 'echarts/core';
import { CanvasRenderer } from 'echarts/renderers';
import { BarChart, PieChart } from 'echarts/charts';
import { TitleComponent, TooltipComponent, LegendComponent, GridComponent } from 'echarts/components';
import VChart from 'vue-echarts';
// 注册必要的ECharts组件
use([
    CanvasRenderer,
    BarChart,
    PieChart,
    TitleComponent,
    TooltipComponent,
    LegendComponent,
    GridComponent
]);
const portfolioStore = usePortfolioStore();
const holdings = computed(() => portfolioStore.holdings);
const portfolioStatus = computed(() => portfolioStore.portfolioStatus);
const rebalanceOperations = computed(() => portfolioStore.rebalanceOperations);
// A1 4.5节：当期投入资金设置
const currentInvestment = ref(7500); // 默认季度定投金额
// A1 4.3节：倾斜配置模式相关数据
const showTiltConfiguration = ref(false);
const tiltSimulationSteps = ref([
    { step: 1, etfName: '创业板ETF', amount: 3000, remaining: 4500, deviation: -0.05 },
    { step: 2, etfName: '纳指ETF', amount: 2500, remaining: 2000, deviation: -0.03 },
    { step: 3, etfName: '中证500ETF', amount: 1500, remaining: 500, deviation: -0.02 },
    { step: 4, etfName: '沪深300ETF', amount: 500, remaining: 0, deviation: -0.01 }
]);
const finalNegativeDeviationChampion = ref({
    etfName: '创业板ETF',
    deviation: -0.05
});
// A1 4.5节：再平衡核心算法相关数据
const showRebalanceAlgorithm = ref(true);
const currentTotalAssets = ref(300000); // 模拟当前总资产
const newTotalAssets = computed(() => currentTotalAssets.value + currentInvestment.value);
const hasThresholdBreach = computed(() => {
    return holdings.value.some(h => h.isOutOfRange);
});
const isQuarterlyRebalanceDay = computed(() => {
    const today = new Date();
    const quarterlyDates = [
        new Date(today.getFullYear(), 3, 1), // 4月1日
        new Date(today.getFullYear(), 6, 1), // 7月1日
        new Date(today.getFullYear(), 9, 1) // 10月1日
    ];
    return quarterlyDates.some(date => date.getDate() === today.getDate() &&
        date.getMonth() === today.getMonth());
});
const isAnnualRebalanceDay = computed(() => {
    const today = new Date();
    return today.getMonth() === 11 && today.getDate() === 30; // 12月30日
});
// A1 4.5节：设置默认投入资金
const setDefaultInvestment = () => {
    if (isQuarterlyRebalanceDay.value || isAnnualRebalanceDay.value) {
        currentInvestment.value = 7500;
        ElMessage.success('已设置为季度定投金额：7,500元');
    }
    else if (hasThresholdBreach.value) {
        currentInvestment.value = 0;
        ElMessage.success('已设置为阈值再平衡金额：0元');
    }
    else {
        currentInvestment.value = 7500;
        ElMessage.success('已设置为默认定投金额：7,500元');
    }
};
// A1 4.5节：获取资金描述
const getInvestmentDescription = () => {
    if (currentInvestment.value === 0)
        return '阈值再平衡模式';
    if (currentInvestment.value === 7500)
        return '季度定投模式';
    return '自定义金额';
};
// A1 4.5节：获取资金警报类型
const getInvestmentAlertType = () => {
    if (currentInvestment.value === 0)
        return 'warning';
    if (currentInvestment.value === 7500)
        return 'success';
    return 'info';
};
const executeRebalance = async (type) => {
    try {
        // 根据再平衡类型设置资金
        if (type === 'threshold') {
            currentInvestment.value = 0;
        }
        else if (type === 'quarterly' || type === 'annual') {
            currentInvestment.value = 7500;
        }
        // 检查是否进入倾斜配置模式
        if (type === 'quarterly' && !hasThresholdBreach.value) {
            showTiltConfiguration.value = true;
            showRebalanceAlgorithm.value = true;
            ElMessage.info('进入倾斜配置模式，正在计算动态分配...');
        }
        else {
            showTiltConfiguration.value = false;
            showRebalanceAlgorithm.value = true;
        }
        await portfolioStore.executeRebalance(type);
        ElMessage.success(`再平衡计算完成，当期投入资金：${formatCurrency(currentInvestment.value)}`);
    }
    catch (error) {
        ElMessage.error('再平衡计算失败');
    }
};
const confirmRebalance = async () => {
    try {
        await ElMessageBox.confirm('确认执行再平衡操作吗？此操作将实际进行交易。', '确认执行', {
            confirmButtonText: '确认执行',
            cancelButtonText: '取消',
            type: 'warning'
        });
        // 这里调用实际执行再平衡的API
        ElMessage.success('再平衡操作已执行');
    }
    catch (error) {
        // 用户取消操作
    }
};
const formatCurrency = (value) => {
    return `¥${(value / 10000).toFixed(2)}万`;
};
// 图表配置（示例数据）
const rebalanceFrequencyChart = computed(() => ({
    tooltip: { trigger: 'axis' },
    xAxis: {
        type: 'category',
        data: ['阈值', '季度', '年度']
    },
    yAxis: { type: 'value', name: '次数' },
    series: [{
            name: '再平衡次数',
            type: 'bar',
            data: [5, 12, 3],
            itemStyle: {
                color: '#1890ff'
            }
        }]
}));
const rebalanceAmountChart = computed(() => ({
    tooltip: { trigger: 'item' },
    series: [{
            name: '操作金额',
            type: 'pie',
            radius: '50%',
            data: [
                { value: 75000, name: '买入操作' },
                { value: 45000, name: '卖出操作' }
            ],
            emphasis: {
                itemStyle: {
                    shadowBlur: 10,
                    shadowOffsetX: 0,
                    shadowColor: 'rgba(0, 0, 0, 0.5)'
                }
            }
        }]
}));
onMounted(() => {
    portfolioStore.fetchHoldings();
});
debugger; /* PartiallyEnd: #3632/scriptSetup.vue */
const __VLS_ctx = {};
let __VLS_components;
let __VLS_directives;
// CSS variable injection 
// CSS variable injection end 
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "rebalance" },
});
const __VLS_0 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_1 = __VLS_asFunctionalComponent(__VLS_0, new __VLS_0({
    header: "再平衡操作",
}));
const __VLS_2 = __VLS_1({
    header: "再平衡操作",
}, ...__VLS_functionalComponentArgsRest(__VLS_1));
__VLS_3.slots.default;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "investment-setting" },
});
const __VLS_4 = {}.ElForm;
/** @type {[typeof __VLS_components.ElForm, typeof __VLS_components.elForm, typeof __VLS_components.ElForm, typeof __VLS_components.elForm, ]} */ ;
// @ts-ignore
const __VLS_5 = __VLS_asFunctionalComponent(__VLS_4, new __VLS_4({
    inline: (true),
    labelWidth: "120px",
}));
const __VLS_6 = __VLS_5({
    inline: (true),
    labelWidth: "120px",
}, ...__VLS_functionalComponentArgsRest(__VLS_5));
__VLS_7.slots.default;
const __VLS_8 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_9 = __VLS_asFunctionalComponent(__VLS_8, new __VLS_8({
    label: "当期投入资金",
}));
const __VLS_10 = __VLS_9({
    label: "当期投入资金",
}, ...__VLS_functionalComponentArgsRest(__VLS_9));
__VLS_11.slots.default;
const __VLS_12 = {}.ElInputNumber;
/** @type {[typeof __VLS_components.ElInputNumber, typeof __VLS_components.elInputNumber, ]} */ ;
// @ts-ignore
const __VLS_13 = __VLS_asFunctionalComponent(__VLS_12, new __VLS_12({
    modelValue: (__VLS_ctx.currentInvestment),
    min: (0),
    max: (20000),
    step: (100),
    controlsPosition: "right",
    ...{ style: {} },
}));
const __VLS_14 = __VLS_13({
    modelValue: (__VLS_ctx.currentInvestment),
    min: (0),
    max: (20000),
    step: (100),
    controlsPosition: "right",
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_13));
__VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
    ...{ style: {} },
});
var __VLS_11;
const __VLS_16 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_17 = __VLS_asFunctionalComponent(__VLS_16, new __VLS_16({}));
const __VLS_18 = __VLS_17({}, ...__VLS_functionalComponentArgsRest(__VLS_17));
__VLS_19.slots.default;
const __VLS_20 = {}.ElButton;
/** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
// @ts-ignore
const __VLS_21 = __VLS_asFunctionalComponent(__VLS_20, new __VLS_20({
    ...{ 'onClick': {} },
    type: "primary",
}));
const __VLS_22 = __VLS_21({
    ...{ 'onClick': {} },
    type: "primary",
}, ...__VLS_functionalComponentArgsRest(__VLS_21));
let __VLS_24;
let __VLS_25;
let __VLS_26;
const __VLS_27 = {
    onClick: (__VLS_ctx.setDefaultInvestment)
};
__VLS_23.slots.default;
var __VLS_23;
var __VLS_19;
var __VLS_7;
const __VLS_28 = {}.ElAlert;
/** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
// @ts-ignore
const __VLS_29 = __VLS_asFunctionalComponent(__VLS_28, new __VLS_28({
    title: (`当前资金设置：${__VLS_ctx.formatCurrency(__VLS_ctx.currentInvestment)}（${__VLS_ctx.getInvestmentDescription()}）`),
    type: (__VLS_ctx.getInvestmentAlertType()),
    showIcon: true,
    closable: (false),
    ...{ style: {} },
}));
const __VLS_30 = __VLS_29({
    title: (`当前资金设置：${__VLS_ctx.formatCurrency(__VLS_ctx.currentInvestment)}（${__VLS_ctx.getInvestmentDescription()}）`),
    type: (__VLS_ctx.getInvestmentAlertType()),
    showIcon: true,
    closable: (false),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_29));
const __VLS_32 = {}.ElRow;
/** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
// @ts-ignore
const __VLS_33 = __VLS_asFunctionalComponent(__VLS_32, new __VLS_32({
    gutter: (20),
    ...{ style: {} },
}));
const __VLS_34 = __VLS_33({
    gutter: (20),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_33));
__VLS_35.slots.default;
const __VLS_36 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_37 = __VLS_asFunctionalComponent(__VLS_36, new __VLS_36({
    span: (8),
}));
const __VLS_38 = __VLS_37({
    span: (8),
}, ...__VLS_functionalComponentArgsRest(__VLS_37));
__VLS_39.slots.default;
const __VLS_40 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_41 = __VLS_asFunctionalComponent(__VLS_40, new __VLS_40({
    ...{ 'onClick': {} },
    shadow: "hover",
    ...{ class: "rebalance-card" },
}));
const __VLS_42 = __VLS_41({
    ...{ 'onClick': {} },
    shadow: "hover",
    ...{ class: "rebalance-card" },
}, ...__VLS_functionalComponentArgsRest(__VLS_41));
let __VLS_44;
let __VLS_45;
let __VLS_46;
const __VLS_47 = {
    onClick: (...[$event]) => {
        __VLS_ctx.executeRebalance('threshold');
    }
};
__VLS_43.slots.default;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "card-content" },
});
const __VLS_48 = {}.ElIcon;
/** @type {[typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, ]} */ ;
// @ts-ignore
const __VLS_49 = __VLS_asFunctionalComponent(__VLS_48, new __VLS_48({
    size: "48",
    color: "#ff4d4f",
}));
const __VLS_50 = __VLS_49({
    size: "48",
    color: "#ff4d4f",
}, ...__VLS_functionalComponentArgsRest(__VLS_49));
__VLS_51.slots.default;
const __VLS_52 = {}.Warning;
/** @type {[typeof __VLS_components.Warning, ]} */ ;
// @ts-ignore
const __VLS_53 = __VLS_asFunctionalComponent(__VLS_52, new __VLS_52({}));
const __VLS_54 = __VLS_53({}, ...__VLS_functionalComponentArgsRest(__VLS_53));
var __VLS_51;
__VLS_asFunctionalElement(__VLS_intrinsicElements.h3, __VLS_intrinsicElements.h3)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
if (__VLS_ctx.hasThresholdBreach) {
    const __VLS_56 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_57 = __VLS_asFunctionalComponent(__VLS_56, new __VLS_56({
        type: "danger",
    }));
    const __VLS_58 = __VLS_57({
        type: "danger",
    }, ...__VLS_functionalComponentArgsRest(__VLS_57));
    __VLS_59.slots.default;
    var __VLS_59;
}
else {
    const __VLS_60 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_61 = __VLS_asFunctionalComponent(__VLS_60, new __VLS_60({
        type: "success",
    }));
    const __VLS_62 = __VLS_61({
        type: "success",
    }, ...__VLS_functionalComponentArgsRest(__VLS_61));
    __VLS_63.slots.default;
    var __VLS_63;
}
var __VLS_43;
var __VLS_39;
const __VLS_64 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_65 = __VLS_asFunctionalComponent(__VLS_64, new __VLS_64({
    span: (8),
}));
const __VLS_66 = __VLS_65({
    span: (8),
}, ...__VLS_functionalComponentArgsRest(__VLS_65));
__VLS_67.slots.default;
const __VLS_68 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_69 = __VLS_asFunctionalComponent(__VLS_68, new __VLS_68({
    ...{ 'onClick': {} },
    shadow: "hover",
    ...{ class: "rebalance-card" },
}));
const __VLS_70 = __VLS_69({
    ...{ 'onClick': {} },
    shadow: "hover",
    ...{ class: "rebalance-card" },
}, ...__VLS_functionalComponentArgsRest(__VLS_69));
let __VLS_72;
let __VLS_73;
let __VLS_74;
const __VLS_75 = {
    onClick: (...[$event]) => {
        __VLS_ctx.executeRebalance('quarterly');
    }
};
__VLS_71.slots.default;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "card-content" },
});
const __VLS_76 = {}.ElIcon;
/** @type {[typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, ]} */ ;
// @ts-ignore
const __VLS_77 = __VLS_asFunctionalComponent(__VLS_76, new __VLS_76({
    size: "48",
    color: "#1890ff",
}));
const __VLS_78 = __VLS_77({
    size: "48",
    color: "#1890ff",
}, ...__VLS_functionalComponentArgsRest(__VLS_77));
__VLS_79.slots.default;
const __VLS_80 = {}.Calendar;
/** @type {[typeof __VLS_components.Calendar, ]} */ ;
// @ts-ignore
const __VLS_81 = __VLS_asFunctionalComponent(__VLS_80, new __VLS_80({}));
const __VLS_82 = __VLS_81({}, ...__VLS_functionalComponentArgsRest(__VLS_81));
var __VLS_79;
__VLS_asFunctionalElement(__VLS_intrinsicElements.h3, __VLS_intrinsicElements.h3)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
if (__VLS_ctx.isQuarterlyRebalanceDay) {
    const __VLS_84 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_85 = __VLS_asFunctionalComponent(__VLS_84, new __VLS_84({
        type: "warning",
    }));
    const __VLS_86 = __VLS_85({
        type: "warning",
    }, ...__VLS_functionalComponentArgsRest(__VLS_85));
    __VLS_87.slots.default;
    var __VLS_87;
}
else {
    const __VLS_88 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_89 = __VLS_asFunctionalComponent(__VLS_88, new __VLS_88({
        type: "info",
    }));
    const __VLS_90 = __VLS_89({
        type: "info",
    }, ...__VLS_functionalComponentArgsRest(__VLS_89));
    __VLS_91.slots.default;
    var __VLS_91;
}
var __VLS_71;
var __VLS_67;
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
    ...{ 'onClick': {} },
    shadow: "hover",
    ...{ class: "rebalance-card" },
}));
const __VLS_98 = __VLS_97({
    ...{ 'onClick': {} },
    shadow: "hover",
    ...{ class: "rebalance-card" },
}, ...__VLS_functionalComponentArgsRest(__VLS_97));
let __VLS_100;
let __VLS_101;
let __VLS_102;
const __VLS_103 = {
    onClick: (...[$event]) => {
        __VLS_ctx.executeRebalance('annual');
    }
};
__VLS_99.slots.default;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "card-content" },
});
const __VLS_104 = {}.ElIcon;
/** @type {[typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, ]} */ ;
// @ts-ignore
const __VLS_105 = __VLS_asFunctionalComponent(__VLS_104, new __VLS_104({
    size: "48",
    color: "#52c41a",
}));
const __VLS_106 = __VLS_105({
    size: "48",
    color: "#52c41a",
}, ...__VLS_functionalComponentArgsRest(__VLS_105));
__VLS_107.slots.default;
const __VLS_108 = {}.Star;
/** @type {[typeof __VLS_components.Star, ]} */ ;
// @ts-ignore
const __VLS_109 = __VLS_asFunctionalComponent(__VLS_108, new __VLS_108({}));
const __VLS_110 = __VLS_109({}, ...__VLS_functionalComponentArgsRest(__VLS_109));
var __VLS_107;
__VLS_asFunctionalElement(__VLS_intrinsicElements.h3, __VLS_intrinsicElements.h3)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
if (__VLS_ctx.isAnnualRebalanceDay) {
    const __VLS_112 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_113 = __VLS_asFunctionalComponent(__VLS_112, new __VLS_112({
        type: "warning",
    }));
    const __VLS_114 = __VLS_113({
        type: "warning",
    }, ...__VLS_functionalComponentArgsRest(__VLS_113));
    __VLS_115.slots.default;
    var __VLS_115;
}
else {
    const __VLS_116 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_117 = __VLS_asFunctionalComponent(__VLS_116, new __VLS_116({
        type: "info",
    }));
    const __VLS_118 = __VLS_117({
        type: "info",
    }, ...__VLS_functionalComponentArgsRest(__VLS_117));
    __VLS_119.slots.default;
    var __VLS_119;
}
var __VLS_99;
var __VLS_95;
var __VLS_35;
var __VLS_3;
if (__VLS_ctx.showTiltConfiguration) {
    const __VLS_120 = {}.ElCard;
    /** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
    // @ts-ignore
    const __VLS_121 = __VLS_asFunctionalComponent(__VLS_120, new __VLS_120({
        header: "倾斜配置模式",
        ...{ class: "tilt-configuration" },
    }));
    const __VLS_122 = __VLS_121({
        header: "倾斜配置模式",
        ...{ class: "tilt-configuration" },
    }, ...__VLS_functionalComponentArgsRest(__VLS_121));
    __VLS_123.slots.default;
    const __VLS_124 = {}.ElAlert;
    /** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
    // @ts-ignore
    const __VLS_125 = __VLS_asFunctionalComponent(__VLS_124, new __VLS_124({
        title: "进入倾斜配置模式",
        description: "无资产突破容忍区间，优先使用新资金将组合推向目标配置",
        type: "info",
        showIcon: true,
        closable: (false),
    }));
    const __VLS_126 = __VLS_125({
        title: "进入倾斜配置模式",
        description: "无资产突破容忍区间，优先使用新资金将组合推向目标配置",
        type: "info",
        showIcon: true,
        closable: (false),
    }, ...__VLS_functionalComponentArgsRest(__VLS_125));
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "tilt-simulation" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
    const __VLS_128 = {}.ElTable;
    /** @type {[typeof __VLS_components.ElTable, typeof __VLS_components.elTable, typeof __VLS_components.ElTable, typeof __VLS_components.elTable, ]} */ ;
    // @ts-ignore
    const __VLS_129 = __VLS_asFunctionalComponent(__VLS_128, new __VLS_128({
        data: (__VLS_ctx.tiltSimulationSteps),
        stripe: true,
    }));
    const __VLS_130 = __VLS_129({
        data: (__VLS_ctx.tiltSimulationSteps),
        stripe: true,
    }, ...__VLS_functionalComponentArgsRest(__VLS_129));
    __VLS_131.slots.default;
    const __VLS_132 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_133 = __VLS_asFunctionalComponent(__VLS_132, new __VLS_132({
        prop: "step",
        label: "步骤",
        width: "80",
    }));
    const __VLS_134 = __VLS_133({
        prop: "step",
        label: "步骤",
        width: "80",
    }, ...__VLS_functionalComponentArgsRest(__VLS_133));
    const __VLS_136 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_137 = __VLS_asFunctionalComponent(__VLS_136, new __VLS_136({
        prop: "etfName",
        label: "分配标的",
    }));
    const __VLS_138 = __VLS_137({
        prop: "etfName",
        label: "分配标的",
    }, ...__VLS_functionalComponentArgsRest(__VLS_137));
    const __VLS_140 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_141 = __VLS_asFunctionalComponent(__VLS_140, new __VLS_140({
        prop: "amount",
        label: "分配金额",
        align: "right",
    }));
    const __VLS_142 = __VLS_141({
        prop: "amount",
        label: "分配金额",
        align: "right",
    }, ...__VLS_functionalComponentArgsRest(__VLS_141));
    __VLS_143.slots.default;
    {
        const { default: __VLS_thisSlot } = __VLS_143.slots;
        const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
        (__VLS_ctx.formatCurrency(row.amount));
    }
    var __VLS_143;
    const __VLS_144 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_145 = __VLS_asFunctionalComponent(__VLS_144, new __VLS_144({
        prop: "remaining",
        label: "剩余资金",
        align: "right",
    }));
    const __VLS_146 = __VLS_145({
        prop: "remaining",
        label: "剩余资金",
        align: "right",
    }, ...__VLS_functionalComponentArgsRest(__VLS_145));
    __VLS_147.slots.default;
    {
        const { default: __VLS_thisSlot } = __VLS_147.slots;
        const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
        (__VLS_ctx.formatCurrency(row.remaining));
    }
    var __VLS_147;
    const __VLS_148 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_149 = __VLS_asFunctionalComponent(__VLS_148, new __VLS_148({
        prop: "deviation",
        label: "负偏离",
        align: "center",
    }));
    const __VLS_150 = __VLS_149({
        prop: "deviation",
        label: "负偏离",
        align: "center",
    }, ...__VLS_functionalComponentArgsRest(__VLS_149));
    __VLS_151.slots.default;
    {
        const { default: __VLS_thisSlot } = __VLS_151.slots;
        const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
        __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
            ...{ style: {} },
        });
        ((row.deviation * 100).toFixed(1));
    }
    var __VLS_151;
    var __VLS_131;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "tilt-result" },
        ...{ style: {} },
    });
    const __VLS_152 = {}.ElAlert;
    /** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
    // @ts-ignore
    const __VLS_153 = __VLS_asFunctionalComponent(__VLS_152, new __VLS_152({
        title: (`最终负偏离冠军：${__VLS_ctx.finalNegativeDeviationChampion.etfName}（负偏离${(__VLS_ctx.finalNegativeDeviationChampion.deviation * 100).toFixed(1)}%）`),
        description: "该ETF被确定为接下来一个季度网格策略的运行标的",
        type: "success",
        showIcon: true,
    }));
    const __VLS_154 = __VLS_153({
        title: (`最终负偏离冠军：${__VLS_ctx.finalNegativeDeviationChampion.etfName}（负偏离${(__VLS_ctx.finalNegativeDeviationChampion.deviation * 100).toFixed(1)}%）`),
        description: "该ETF被确定为接下来一个季度网格策略的运行标的",
        type: "success",
        showIcon: true,
    }, ...__VLS_functionalComponentArgsRest(__VLS_153));
    var __VLS_123;
}
if (__VLS_ctx.showRebalanceAlgorithm) {
    const __VLS_156 = {}.ElCard;
    /** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
    // @ts-ignore
    const __VLS_157 = __VLS_asFunctionalComponent(__VLS_156, new __VLS_156({
        header: "再平衡核心算法",
        ...{ class: "rebalance-algorithm" },
    }));
    const __VLS_158 = __VLS_157({
        header: "再平衡核心算法",
        ...{ class: "rebalance-algorithm" },
    }, ...__VLS_functionalComponentArgsRest(__VLS_157));
    __VLS_159.slots.default;
    const __VLS_160 = {}.ElRow;
    /** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
    // @ts-ignore
    const __VLS_161 = __VLS_asFunctionalComponent(__VLS_160, new __VLS_160({
        gutter: (20),
    }));
    const __VLS_162 = __VLS_161({
        gutter: (20),
    }, ...__VLS_functionalComponentArgsRest(__VLS_161));
    __VLS_163.slots.default;
    const __VLS_164 = {}.ElCol;
    /** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
    // @ts-ignore
    const __VLS_165 = __VLS_asFunctionalComponent(__VLS_164, new __VLS_164({
        span: (8),
    }));
    const __VLS_166 = __VLS_165({
        span: (8),
    }, ...__VLS_functionalComponentArgsRest(__VLS_165));
    __VLS_167.slots.default;
    const __VLS_168 = {}.ElCard;
    /** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
    // @ts-ignore
    const __VLS_169 = __VLS_asFunctionalComponent(__VLS_168, new __VLS_168({
        shadow: "hover",
    }));
    const __VLS_170 = __VLS_169({
        shadow: "hover",
    }, ...__VLS_functionalComponentArgsRest(__VLS_169));
    __VLS_171.slots.default;
    {
        const { header: __VLS_thisSlot } = __VLS_171.slots;
        __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
            ...{ style: {} },
        });
    }
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "algorithm-steps" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "step" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({
        ...{ class: "formula" },
    });
    (__VLS_ctx.formatCurrency(__VLS_ctx.currentTotalAssets));
    (__VLS_ctx.formatCurrency(__VLS_ctx.currentInvestment));
    (__VLS_ctx.formatCurrency(__VLS_ctx.newTotalAssets));
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "step" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "step" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    var __VLS_171;
    var __VLS_167;
    const __VLS_172 = {}.ElCol;
    /** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
    // @ts-ignore
    const __VLS_173 = __VLS_asFunctionalComponent(__VLS_172, new __VLS_172({
        span: (16),
    }));
    const __VLS_174 = __VLS_173({
        span: (16),
    }, ...__VLS_functionalComponentArgsRest(__VLS_173));
    __VLS_175.slots.default;
    const __VLS_176 = {}.ElCard;
    /** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
    // @ts-ignore
    const __VLS_177 = __VLS_asFunctionalComponent(__VLS_176, new __VLS_176({
        shadow: "hover",
    }));
    const __VLS_178 = __VLS_177({
        shadow: "hover",
    }, ...__VLS_functionalComponentArgsRest(__VLS_177));
    __VLS_179.slots.default;
    {
        const { header: __VLS_thisSlot } = __VLS_179.slots;
        __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
            ...{ style: {} },
        });
    }
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "calculation-basis" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.ul, __VLS_intrinsicElements.ul)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.ul, __VLS_intrinsicElements.ul)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "current-values" },
        ...{ style: {} },
    });
    const __VLS_180 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_181 = __VLS_asFunctionalComponent(__VLS_180, new __VLS_180({
        type: "info",
    }));
    const __VLS_182 = __VLS_181({
        type: "info",
    }, ...__VLS_functionalComponentArgsRest(__VLS_181));
    __VLS_183.slots.default;
    (__VLS_ctx.formatCurrency(__VLS_ctx.currentTotalAssets));
    var __VLS_183;
    const __VLS_184 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_185 = __VLS_asFunctionalComponent(__VLS_184, new __VLS_184({
        type: "success",
        ...{ style: {} },
    }));
    const __VLS_186 = __VLS_185({
        type: "success",
        ...{ style: {} },
    }, ...__VLS_functionalComponentArgsRest(__VLS_185));
    __VLS_187.slots.default;
    (__VLS_ctx.formatCurrency(__VLS_ctx.newTotalAssets));
    var __VLS_187;
    var __VLS_179;
    var __VLS_175;
    var __VLS_163;
    var __VLS_159;
}
if (__VLS_ctx.rebalanceOperations.length > 0) {
    const __VLS_188 = {}.ElCard;
    /** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
    // @ts-ignore
    const __VLS_189 = __VLS_asFunctionalComponent(__VLS_188, new __VLS_188({
        header: "再平衡操作清单",
    }));
    const __VLS_190 = __VLS_189({
        header: "再平衡操作清单",
    }, ...__VLS_functionalComponentArgsRest(__VLS_189));
    __VLS_191.slots.default;
    const __VLS_192 = {}.ElTable;
    /** @type {[typeof __VLS_components.ElTable, typeof __VLS_components.elTable, typeof __VLS_components.ElTable, typeof __VLS_components.elTable, ]} */ ;
    // @ts-ignore
    const __VLS_193 = __VLS_asFunctionalComponent(__VLS_192, new __VLS_192({
        data: (__VLS_ctx.rebalanceOperations),
        stripe: true,
    }));
    const __VLS_194 = __VLS_193({
        data: (__VLS_ctx.rebalanceOperations),
        stripe: true,
    }, ...__VLS_functionalComponentArgsRest(__VLS_193));
    __VLS_195.slots.default;
    const __VLS_196 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_197 = __VLS_asFunctionalComponent(__VLS_196, new __VLS_196({
        prop: "code",
        label: "ETF代码",
        width: "120",
    }));
    const __VLS_198 = __VLS_197({
        prop: "code",
        label: "ETF代码",
        width: "120",
    }, ...__VLS_functionalComponentArgsRest(__VLS_197));
    const __VLS_200 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_201 = __VLS_asFunctionalComponent(__VLS_200, new __VLS_200({
        prop: "name",
        label: "资产名称",
    }));
    const __VLS_202 = __VLS_201({
        prop: "name",
        label: "资产名称",
    }, ...__VLS_functionalComponentArgsRest(__VLS_201));
    const __VLS_204 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_205 = __VLS_asFunctionalComponent(__VLS_204, new __VLS_204({
        label: "操作",
        width: "100",
        align: "center",
    }));
    const __VLS_206 = __VLS_205({
        label: "操作",
        width: "100",
        align: "center",
    }, ...__VLS_functionalComponentArgsRest(__VLS_205));
    __VLS_207.slots.default;
    {
        const { default: __VLS_thisSlot } = __VLS_207.slots;
        const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
        const __VLS_208 = {}.ElTag;
        /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
        // @ts-ignore
        const __VLS_209 = __VLS_asFunctionalComponent(__VLS_208, new __VLS_208({
            type: (row.operation === 'buy' ? 'success' : 'danger'),
        }));
        const __VLS_210 = __VLS_209({
            type: (row.operation === 'buy' ? 'success' : 'danger'),
        }, ...__VLS_functionalComponentArgsRest(__VLS_209));
        __VLS_211.slots.default;
        (row.operation === 'buy' ? '买入' : '卖出');
        var __VLS_211;
    }
    var __VLS_207;
    const __VLS_212 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_213 = __VLS_asFunctionalComponent(__VLS_212, new __VLS_212({
        label: "操作金额",
        width: "120",
        align: "right",
    }));
    const __VLS_214 = __VLS_213({
        label: "操作金额",
        width: "120",
        align: "right",
    }, ...__VLS_functionalComponentArgsRest(__VLS_213));
    __VLS_215.slots.default;
    {
        const { default: __VLS_thisSlot } = __VLS_215.slots;
        const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
        (__VLS_ctx.formatCurrency(row.amount));
    }
    var __VLS_215;
    const __VLS_216 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_217 = __VLS_asFunctionalComponent(__VLS_216, new __VLS_216({
        label: "操作数量",
        width: "120",
        align: "right",
    }));
    const __VLS_218 = __VLS_217({
        label: "操作数量",
        width: "120",
        align: "right",
    }, ...__VLS_functionalComponentArgsRest(__VLS_217));
    __VLS_219.slots.default;
    {
        const { default: __VLS_thisSlot } = __VLS_219.slots;
        const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
        (row.quantity.toLocaleString());
    }
    var __VLS_219;
    const __VLS_220 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_221 = __VLS_asFunctionalComponent(__VLS_220, new __VLS_220({
        label: "当前权重",
        width: "120",
        align: "center",
    }));
    const __VLS_222 = __VLS_221({
        label: "当前权重",
        width: "120",
        align: "center",
    }, ...__VLS_functionalComponentArgsRest(__VLS_221));
    __VLS_223.slots.default;
    {
        const { default: __VLS_thisSlot } = __VLS_223.slots;
        const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
        ((row.currentWeight * 100).toFixed(1));
    }
    var __VLS_223;
    const __VLS_224 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_225 = __VLS_asFunctionalComponent(__VLS_224, new __VLS_224({
        label: "目标权重",
        width: "120",
        align: "center",
    }));
    const __VLS_226 = __VLS_225({
        label: "目标权重",
        width: "120",
        align: "center",
    }, ...__VLS_functionalComponentArgsRest(__VLS_225));
    __VLS_227.slots.default;
    {
        const { default: __VLS_thisSlot } = __VLS_227.slots;
        const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
        ((row.targetWeight * 100).toFixed(1));
    }
    var __VLS_227;
    const __VLS_228 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_229 = __VLS_asFunctionalComponent(__VLS_228, new __VLS_228({
        label: "偏离",
        width: "100",
        align: "center",
    }));
    const __VLS_230 = __VLS_229({
        label: "偏离",
        width: "100",
        align: "center",
    }, ...__VLS_functionalComponentArgsRest(__VLS_229));
    __VLS_231.slots.default;
    {
        const { default: __VLS_thisSlot } = __VLS_231.slots;
        const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
        __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
            ...{ class: ({ 'positive': row.deviation > 0, 'negative': row.deviation < 0 }) },
        });
        (row.deviation > 0 ? '+' : '');
        (row.deviation.toFixed(1));
    }
    var __VLS_231;
    var __VLS_195;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ style: {} },
    });
    const __VLS_232 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_233 = __VLS_asFunctionalComponent(__VLS_232, new __VLS_232({
        ...{ 'onClick': {} },
        type: "primary",
        size: "large",
    }));
    const __VLS_234 = __VLS_233({
        ...{ 'onClick': {} },
        type: "primary",
        size: "large",
    }, ...__VLS_functionalComponentArgsRest(__VLS_233));
    let __VLS_236;
    let __VLS_237;
    let __VLS_238;
    const __VLS_239 = {
        onClick: (__VLS_ctx.confirmRebalance)
    };
    __VLS_235.slots.default;
    var __VLS_235;
    var __VLS_191;
}
const __VLS_240 = {}.ElRow;
/** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
// @ts-ignore
const __VLS_241 = __VLS_asFunctionalComponent(__VLS_240, new __VLS_240({
    gutter: (20),
    ...{ class: "charts-row" },
}));
const __VLS_242 = __VLS_241({
    gutter: (20),
    ...{ class: "charts-row" },
}, ...__VLS_functionalComponentArgsRest(__VLS_241));
__VLS_243.slots.default;
const __VLS_244 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_245 = __VLS_asFunctionalComponent(__VLS_244, new __VLS_244({
    span: (12),
}));
const __VLS_246 = __VLS_245({
    span: (12),
}, ...__VLS_functionalComponentArgsRest(__VLS_245));
__VLS_247.slots.default;
const __VLS_248 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_249 = __VLS_asFunctionalComponent(__VLS_248, new __VLS_248({
    header: "再平衡频率统计",
}));
const __VLS_250 = __VLS_249({
    header: "再平衡频率统计",
}, ...__VLS_functionalComponentArgsRest(__VLS_249));
__VLS_251.slots.default;
const __VLS_252 = {}.VChart;
/** @type {[typeof __VLS_components.VChart, typeof __VLS_components.vChart, ]} */ ;
// @ts-ignore
const __VLS_253 = __VLS_asFunctionalComponent(__VLS_252, new __VLS_252({
    option: (__VLS_ctx.rebalanceFrequencyChart),
    ...{ style: {} },
}));
const __VLS_254 = __VLS_253({
    option: (__VLS_ctx.rebalanceFrequencyChart),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_253));
var __VLS_251;
var __VLS_247;
const __VLS_256 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_257 = __VLS_asFunctionalComponent(__VLS_256, new __VLS_256({
    span: (12),
}));
const __VLS_258 = __VLS_257({
    span: (12),
}, ...__VLS_functionalComponentArgsRest(__VLS_257));
__VLS_259.slots.default;
const __VLS_260 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_261 = __VLS_asFunctionalComponent(__VLS_260, new __VLS_260({
    header: "再平衡操作金额分布",
}));
const __VLS_262 = __VLS_261({
    header: "再平衡操作金额分布",
}, ...__VLS_functionalComponentArgsRest(__VLS_261));
__VLS_263.slots.default;
const __VLS_264 = {}.VChart;
/** @type {[typeof __VLS_components.VChart, typeof __VLS_components.vChart, ]} */ ;
// @ts-ignore
const __VLS_265 = __VLS_asFunctionalComponent(__VLS_264, new __VLS_264({
    option: (__VLS_ctx.rebalanceAmountChart),
    ...{ style: {} },
}));
const __VLS_266 = __VLS_265({
    option: (__VLS_ctx.rebalanceAmountChart),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_265));
var __VLS_263;
var __VLS_259;
var __VLS_243;
/** @type {__VLS_StyleScopedClasses['rebalance']} */ ;
/** @type {__VLS_StyleScopedClasses['investment-setting']} */ ;
/** @type {__VLS_StyleScopedClasses['rebalance-card']} */ ;
/** @type {__VLS_StyleScopedClasses['card-content']} */ ;
/** @type {__VLS_StyleScopedClasses['rebalance-card']} */ ;
/** @type {__VLS_StyleScopedClasses['card-content']} */ ;
/** @type {__VLS_StyleScopedClasses['rebalance-card']} */ ;
/** @type {__VLS_StyleScopedClasses['card-content']} */ ;
/** @type {__VLS_StyleScopedClasses['tilt-configuration']} */ ;
/** @type {__VLS_StyleScopedClasses['tilt-simulation']} */ ;
/** @type {__VLS_StyleScopedClasses['tilt-result']} */ ;
/** @type {__VLS_StyleScopedClasses['rebalance-algorithm']} */ ;
/** @type {__VLS_StyleScopedClasses['algorithm-steps']} */ ;
/** @type {__VLS_StyleScopedClasses['step']} */ ;
/** @type {__VLS_StyleScopedClasses['formula']} */ ;
/** @type {__VLS_StyleScopedClasses['step']} */ ;
/** @type {__VLS_StyleScopedClasses['step']} */ ;
/** @type {__VLS_StyleScopedClasses['calculation-basis']} */ ;
/** @type {__VLS_StyleScopedClasses['current-values']} */ ;
/** @type {__VLS_StyleScopedClasses['charts-row']} */ ;
var __VLS_dollars;
const __VLS_self = (await import('vue')).defineComponent({
    setup() {
        return {
            Warning: Warning,
            Calendar: Calendar,
            Star: Star,
            VChart: VChart,
            rebalanceOperations: rebalanceOperations,
            currentInvestment: currentInvestment,
            showTiltConfiguration: showTiltConfiguration,
            tiltSimulationSteps: tiltSimulationSteps,
            finalNegativeDeviationChampion: finalNegativeDeviationChampion,
            showRebalanceAlgorithm: showRebalanceAlgorithm,
            currentTotalAssets: currentTotalAssets,
            newTotalAssets: newTotalAssets,
            hasThresholdBreach: hasThresholdBreach,
            isQuarterlyRebalanceDay: isQuarterlyRebalanceDay,
            isAnnualRebalanceDay: isAnnualRebalanceDay,
            setDefaultInvestment: setDefaultInvestment,
            getInvestmentDescription: getInvestmentDescription,
            getInvestmentAlertType: getInvestmentAlertType,
            executeRebalance: executeRebalance,
            confirmRebalance: confirmRebalance,
            formatCurrency: formatCurrency,
            rebalanceFrequencyChart: rebalanceFrequencyChart,
            rebalanceAmountChart: rebalanceAmountChart,
        };
    },
});
export default (await import('vue')).defineComponent({
    setup() {
        return {};
    },
});
; /* PartiallyEnd: #4569/main.vue */
