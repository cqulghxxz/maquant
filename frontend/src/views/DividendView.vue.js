import { ref, computed, onMounted } from 'vue';
import { ElMessage } from 'element-plus';
// 股息统计数据
const annualDividend = ref(8500);
const quarterDividend = ref(2100);
const quarterTrend = ref(12.5);
const dividendYield = ref(2.8);
const reinvestmentStatus = ref(true);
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
]);
// 股息纪律检查
const dividendWithdrawalCheck = ref(true);
const dividendIdleCheck = ref(true);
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
]);
// 分页数据
const currentPage = ref(1);
const pageSize = ref(10);
const totalRecords = ref(25);
// 再投资流程状态
const reinvestmentStep = ref(3);
// 计算属性
const annualProgress = computed(() => {
    return Math.round((annualDividend.value / 10000) * 100);
});
// 方法
const formatAmount = (amount) => {
    return amount.toLocaleString('zh-CN');
};
const getStatusTagType = (status) => {
    const statusMap = {
        '已完成': 'success',
        '进行中': 'warning',
        '待处理': 'info',
        '异常': 'danger'
    };
    return statusMap[status] || 'info';
};
const viewDividendHistory = (row) => {
    ElMessage.info(`查看 ${row.etfName} 的股息历史记录`);
};
const runDisciplineCheck = () => {
    ElMessage.success('股息纪律检查已完成');
};
const viewDisciplineReport = () => {
    ElMessage.info('查看股息纪律检查报告');
};
const viewDividendDetail = (row) => {
    ElMessage.info(`查看股息详情：${row.etfCode} - ${row.date}`);
};
const handlePageChange = (page) => {
    currentPage.value = page;
    ElMessage.info(`切换到第 ${page} 页`);
};
onMounted(() => {
    console.log('股息管理页面已加载');
});
debugger; /* PartiallyEnd: #3632/scriptSetup.vue */
const __VLS_ctx = {};
let __VLS_components;
let __VLS_directives;
/** @type {__VLS_StyleScopedClasses['process-explanation']} */ ;
/** @type {__VLS_StyleScopedClasses['process-explanation']} */ ;
// CSS variable injection 
// CSS variable injection end 
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "dividend-container" },
});
const __VLS_0 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_1 = __VLS_asFunctionalComponent(__VLS_0, new __VLS_0({
    header: "红利处理与股息再投资管理",
    ...{ class: "dividend-card" },
}));
const __VLS_2 = __VLS_1({
    header: "红利处理与股息再投资管理",
    ...{ class: "dividend-card" },
}, ...__VLS_functionalComponentArgsRest(__VLS_1));
__VLS_3.slots.default;
const __VLS_4 = {}.ElAlert;
/** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
// @ts-ignore
const __VLS_5 = __VLS_asFunctionalComponent(__VLS_4, new __VLS_4({
    title: "核心原则：所有股息收入必须用于再投资，维持复利效应与战略资产配置",
    type: "warning",
    description: "股息是组合的内生性增长，严禁转出消费或闲置。所有股息收入将在季度再平衡时自动按目标权重配置。",
    showIcon: true,
    closable: (false),
    ...{ style: {} },
}));
const __VLS_6 = __VLS_5({
    title: "核心原则：所有股息收入必须用于再投资，维持复利效应与战略资产配置",
    type: "warning",
    description: "股息是组合的内生性增长，严禁转出消费或闲置。所有股息收入将在季度再平衡时自动按目标权重配置。",
    showIcon: true,
    closable: (false),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_5));
const __VLS_8 = {}.ElRow;
/** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
// @ts-ignore
const __VLS_9 = __VLS_asFunctionalComponent(__VLS_8, new __VLS_8({
    gutter: (20),
    ...{ class: "dividend-overview" },
}));
const __VLS_10 = __VLS_9({
    gutter: (20),
    ...{ class: "dividend-overview" },
}, ...__VLS_functionalComponentArgsRest(__VLS_9));
__VLS_11.slots.default;
const __VLS_12 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_13 = __VLS_asFunctionalComponent(__VLS_12, new __VLS_12({
    span: (6),
}));
const __VLS_14 = __VLS_13({
    span: (6),
}, ...__VLS_functionalComponentArgsRest(__VLS_13));
__VLS_15.slots.default;
const __VLS_16 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_17 = __VLS_asFunctionalComponent(__VLS_16, new __VLS_16({
    shadow: "hover",
}));
const __VLS_18 = __VLS_17({
    shadow: "hover",
}, ...__VLS_functionalComponentArgsRest(__VLS_17));
__VLS_19.slots.default;
{
    const { header: __VLS_thisSlot } = __VLS_19.slots;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ style: {} },
    });
}
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "dividend-stat" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "stat-value" },
});
(__VLS_ctx.formatAmount(__VLS_ctx.annualDividend));
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "stat-label" },
});
const __VLS_20 = {}.ElProgress;
/** @type {[typeof __VLS_components.ElProgress, typeof __VLS_components.elProgress, ]} */ ;
// @ts-ignore
const __VLS_21 = __VLS_asFunctionalComponent(__VLS_20, new __VLS_20({
    percentage: (__VLS_ctx.annualProgress),
    status: "success",
    ...{ style: {} },
}));
const __VLS_22 = __VLS_21({
    percentage: (__VLS_ctx.annualProgress),
    status: "success",
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_21));
var __VLS_19;
var __VLS_15;
const __VLS_24 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_25 = __VLS_asFunctionalComponent(__VLS_24, new __VLS_24({
    span: (6),
}));
const __VLS_26 = __VLS_25({
    span: (6),
}, ...__VLS_functionalComponentArgsRest(__VLS_25));
__VLS_27.slots.default;
const __VLS_28 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_29 = __VLS_asFunctionalComponent(__VLS_28, new __VLS_28({
    shadow: "hover",
}));
const __VLS_30 = __VLS_29({
    shadow: "hover",
}, ...__VLS_functionalComponentArgsRest(__VLS_29));
__VLS_31.slots.default;
{
    const { header: __VLS_thisSlot } = __VLS_31.slots;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ style: {} },
    });
}
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "dividend-stat" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "stat-value" },
});
(__VLS_ctx.formatAmount(__VLS_ctx.quarterDividend));
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "stat-label" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "stat-trend" },
});
const __VLS_32 = {}.ElTag;
/** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
// @ts-ignore
const __VLS_33 = __VLS_asFunctionalComponent(__VLS_32, new __VLS_32({
    type: (__VLS_ctx.quarterTrend > 0 ? 'success' : 'danger'),
    size: "small",
}));
const __VLS_34 = __VLS_33({
    type: (__VLS_ctx.quarterTrend > 0 ? 'success' : 'danger'),
    size: "small",
}, ...__VLS_functionalComponentArgsRest(__VLS_33));
__VLS_35.slots.default;
(__VLS_ctx.quarterTrend > 0 ? '↑' : '↓');
(Math.abs(__VLS_ctx.quarterTrend));
var __VLS_35;
var __VLS_31;
var __VLS_27;
const __VLS_36 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_37 = __VLS_asFunctionalComponent(__VLS_36, new __VLS_36({
    span: (6),
}));
const __VLS_38 = __VLS_37({
    span: (6),
}, ...__VLS_functionalComponentArgsRest(__VLS_37));
__VLS_39.slots.default;
const __VLS_40 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_41 = __VLS_asFunctionalComponent(__VLS_40, new __VLS_40({
    shadow: "hover",
}));
const __VLS_42 = __VLS_41({
    shadow: "hover",
}, ...__VLS_functionalComponentArgsRest(__VLS_41));
__VLS_43.slots.default;
{
    const { header: __VLS_thisSlot } = __VLS_43.slots;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ style: {} },
    });
}
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "dividend-stat" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "stat-value" },
});
(__VLS_ctx.dividendYield);
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "stat-label" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "stat-comparison" },
});
var __VLS_43;
var __VLS_39;
const __VLS_44 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_45 = __VLS_asFunctionalComponent(__VLS_44, new __VLS_44({
    span: (6),
}));
const __VLS_46 = __VLS_45({
    span: (6),
}, ...__VLS_functionalComponentArgsRest(__VLS_45));
__VLS_47.slots.default;
const __VLS_48 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_49 = __VLS_asFunctionalComponent(__VLS_48, new __VLS_48({
    shadow: "hover",
}));
const __VLS_50 = __VLS_49({
    shadow: "hover",
}, ...__VLS_functionalComponentArgsRest(__VLS_49));
__VLS_51.slots.default;
{
    const { header: __VLS_thisSlot } = __VLS_51.slots;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ style: {} },
    });
}
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "dividend-stat" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "stat-value" },
});
(__VLS_ctx.reinvestmentStatus ? '正常' : '待处理');
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "stat-label" },
});
const __VLS_52 = {}.ElTag;
/** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
// @ts-ignore
const __VLS_53 = __VLS_asFunctionalComponent(__VLS_52, new __VLS_52({
    type: (__VLS_ctx.reinvestmentStatus ? 'success' : 'warning'),
    size: "small",
}));
const __VLS_54 = __VLS_53({
    type: (__VLS_ctx.reinvestmentStatus ? 'success' : 'warning'),
    size: "small",
}, ...__VLS_functionalComponentArgsRest(__VLS_53));
__VLS_55.slots.default;
(__VLS_ctx.reinvestmentStatus ? '已配置' : '待再平衡');
var __VLS_55;
var __VLS_51;
var __VLS_47;
var __VLS_11;
const __VLS_56 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_57 = __VLS_asFunctionalComponent(__VLS_56, new __VLS_56({
    header: "ETF股息分布",
    ...{ class: "etf-distribution" },
    ...{ style: {} },
}));
const __VLS_58 = __VLS_57({
    header: "ETF股息分布",
    ...{ class: "etf-distribution" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_57));
__VLS_59.slots.default;
const __VLS_60 = {}.ElTable;
/** @type {[typeof __VLS_components.ElTable, typeof __VLS_components.elTable, typeof __VLS_components.ElTable, typeof __VLS_components.elTable, ]} */ ;
// @ts-ignore
const __VLS_61 = __VLS_asFunctionalComponent(__VLS_60, new __VLS_60({
    data: (__VLS_ctx.etfDividendData),
    ...{ style: {} },
}));
const __VLS_62 = __VLS_61({
    data: (__VLS_ctx.etfDividendData),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_61));
__VLS_63.slots.default;
const __VLS_64 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_65 = __VLS_asFunctionalComponent(__VLS_64, new __VLS_64({
    prop: "etfCode",
    label: "ETF代码",
    width: "120",
}));
const __VLS_66 = __VLS_65({
    prop: "etfCode",
    label: "ETF代码",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_65));
const __VLS_68 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_69 = __VLS_asFunctionalComponent(__VLS_68, new __VLS_68({
    prop: "etfName",
    label: "ETF名称",
    width: "150",
}));
const __VLS_70 = __VLS_69({
    prop: "etfName",
    label: "ETF名称",
    width: "150",
}, ...__VLS_functionalComponentArgsRest(__VLS_69));
const __VLS_72 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_73 = __VLS_asFunctionalComponent(__VLS_72, new __VLS_72({
    prop: "annualDividend",
    label: "年度股息",
    width: "120",
}));
const __VLS_74 = __VLS_73({
    prop: "annualDividend",
    label: "年度股息",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_73));
__VLS_75.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_75.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    (__VLS_ctx.formatAmount(row.annualDividend));
}
var __VLS_75;
const __VLS_76 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_77 = __VLS_asFunctionalComponent(__VLS_76, new __VLS_76({
    prop: "dividendYield",
    label: "股息率",
    width: "100",
}));
const __VLS_78 = __VLS_77({
    prop: "dividendYield",
    label: "股息率",
    width: "100",
}, ...__VLS_functionalComponentArgsRest(__VLS_77));
__VLS_79.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_79.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    (row.dividendYield);
}
var __VLS_79;
const __VLS_80 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_81 = __VLS_asFunctionalComponent(__VLS_80, new __VLS_80({
    prop: "lastPayment",
    label: "最后发放",
    width: "120",
}));
const __VLS_82 = __VLS_81({
    prop: "lastPayment",
    label: "最后发放",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_81));
const __VLS_84 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_85 = __VLS_asFunctionalComponent(__VLS_84, new __VLS_84({
    prop: "nextPayment",
    label: "预计下次",
    width: "120",
}));
const __VLS_86 = __VLS_85({
    prop: "nextPayment",
    label: "预计下次",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_85));
const __VLS_88 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_89 = __VLS_asFunctionalComponent(__VLS_88, new __VLS_88({
    prop: "status",
    label: "状态",
    width: "100",
}));
const __VLS_90 = __VLS_89({
    prop: "status",
    label: "状态",
    width: "100",
}, ...__VLS_functionalComponentArgsRest(__VLS_89));
__VLS_91.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_91.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_92 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_93 = __VLS_asFunctionalComponent(__VLS_92, new __VLS_92({
        type: (row.status === '正常' ? 'success' : 'warning'),
        size: "small",
    }));
    const __VLS_94 = __VLS_93({
        type: (row.status === '正常' ? 'success' : 'warning'),
        size: "small",
    }, ...__VLS_functionalComponentArgsRest(__VLS_93));
    __VLS_95.slots.default;
    (row.status);
    var __VLS_95;
}
var __VLS_91;
const __VLS_96 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_97 = __VLS_asFunctionalComponent(__VLS_96, new __VLS_96({
    label: "操作",
    width: "120",
}));
const __VLS_98 = __VLS_97({
    label: "操作",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_97));
__VLS_99.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_99.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_100 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_101 = __VLS_asFunctionalComponent(__VLS_100, new __VLS_100({
        ...{ 'onClick': {} },
        link: true,
    }));
    const __VLS_102 = __VLS_101({
        ...{ 'onClick': {} },
        link: true,
    }, ...__VLS_functionalComponentArgsRest(__VLS_101));
    let __VLS_104;
    let __VLS_105;
    let __VLS_106;
    const __VLS_107 = {
        onClick: (...[$event]) => {
            __VLS_ctx.viewDividendHistory(row);
        }
    };
    __VLS_103.slots.default;
    var __VLS_103;
}
var __VLS_99;
var __VLS_63;
var __VLS_59;
const __VLS_108 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_109 = __VLS_asFunctionalComponent(__VLS_108, new __VLS_108({
    header: "股息再投资流程",
    ...{ class: "reinvestment-process" },
    ...{ style: {} },
}));
const __VLS_110 = __VLS_109({
    header: "股息再投资流程",
    ...{ class: "reinvestment-process" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_109));
__VLS_111.slots.default;
const __VLS_112 = {}.ElSteps;
/** @type {[typeof __VLS_components.ElSteps, typeof __VLS_components.elSteps, typeof __VLS_components.ElSteps, typeof __VLS_components.elSteps, ]} */ ;
// @ts-ignore
const __VLS_113 = __VLS_asFunctionalComponent(__VLS_112, new __VLS_112({
    active: (__VLS_ctx.reinvestmentStep),
    alignCenter: true,
}));
const __VLS_114 = __VLS_113({
    active: (__VLS_ctx.reinvestmentStep),
    alignCenter: true,
}, ...__VLS_functionalComponentArgsRest(__VLS_113));
__VLS_115.slots.default;
const __VLS_116 = {}.ElStep;
/** @type {[typeof __VLS_components.ElStep, typeof __VLS_components.elStep, ]} */ ;
// @ts-ignore
const __VLS_117 = __VLS_asFunctionalComponent(__VLS_116, new __VLS_116({
    title: "股息到账",
    description: "ETF发放现金股息到证券账户",
}));
const __VLS_118 = __VLS_117({
    title: "股息到账",
    description: "ETF发放现金股息到证券账户",
}, ...__VLS_functionalComponentArgsRest(__VLS_117));
const __VLS_120 = {}.ElStep;
/** @type {[typeof __VLS_components.ElStep, typeof __VLS_components.elStep, ]} */ ;
// @ts-ignore
const __VLS_121 = __VLS_asFunctionalComponent(__VLS_120, new __VLS_120({
    title: "自动纳入",
    description: "股息自动成为总资产现金部分",
}));
const __VLS_122 = __VLS_121({
    title: "自动纳入",
    description: "股息自动成为总资产现金部分",
}, ...__VLS_functionalComponentArgsRest(__VLS_121));
const __VLS_124 = {}.ElStep;
/** @type {[typeof __VLS_components.ElStep, typeof __VLS_components.elStep, ]} */ ;
// @ts-ignore
const __VLS_125 = __VLS_asFunctionalComponent(__VLS_124, new __VLS_124({
    title: "再平衡计算",
    description: "季度再平衡时按目标权重配置",
}));
const __VLS_126 = __VLS_125({
    title: "再平衡计算",
    description: "季度再平衡时按目标权重配置",
}, ...__VLS_functionalComponentArgsRest(__VLS_125));
const __VLS_128 = {}.ElStep;
/** @type {[typeof __VLS_components.ElStep, typeof __VLS_components.elStep, ]} */ ;
// @ts-ignore
const __VLS_129 = __VLS_asFunctionalComponent(__VLS_128, new __VLS_128({
    title: "自动投资",
    description: "通过再平衡算法实现股息再投资",
}));
const __VLS_130 = __VLS_129({
    title: "自动投资",
    description: "通过再平衡算法实现股息再投资",
}, ...__VLS_functionalComponentArgsRest(__VLS_129));
const __VLS_132 = {}.ElStep;
/** @type {[typeof __VLS_components.ElStep, typeof __VLS_components.elStep, ]} */ ;
// @ts-ignore
const __VLS_133 = __VLS_asFunctionalComponent(__VLS_132, new __VLS_132({
    title: "记录归档",
    description: "完整的股息再投资记录归档",
}));
const __VLS_134 = __VLS_133({
    title: "记录归档",
    description: "完整的股息再投资记录归档",
}, ...__VLS_functionalComponentArgsRest(__VLS_133));
var __VLS_115;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "process-explanation" },
    ...{ style: {} },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.ol, __VLS_intrinsicElements.ol)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
var __VLS_111;
const __VLS_136 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_137 = __VLS_asFunctionalComponent(__VLS_136, new __VLS_136({
    header: "股息纪律检查",
    ...{ class: "discipline-check" },
    ...{ style: {} },
}));
const __VLS_138 = __VLS_137({
    header: "股息纪律检查",
    ...{ class: "discipline-check" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_137));
__VLS_139.slots.default;
const __VLS_140 = {}.ElRow;
/** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
// @ts-ignore
const __VLS_141 = __VLS_asFunctionalComponent(__VLS_140, new __VLS_140({
    gutter: (20),
}));
const __VLS_142 = __VLS_141({
    gutter: (20),
}, ...__VLS_functionalComponentArgsRest(__VLS_141));
__VLS_143.slots.default;
const __VLS_144 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_145 = __VLS_asFunctionalComponent(__VLS_144, new __VLS_144({
    span: (12),
}));
const __VLS_146 = __VLS_145({
    span: (12),
}, ...__VLS_functionalComponentArgsRest(__VLS_145));
__VLS_147.slots.default;
const __VLS_148 = {}.ElAlert;
/** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
// @ts-ignore
const __VLS_149 = __VLS_asFunctionalComponent(__VLS_148, new __VLS_148({
    title: "股息转出消费检查",
    type: (__VLS_ctx.dividendWithdrawalCheck ? 'success' : 'error'),
    description: (__VLS_ctx.dividendWithdrawalCheck ? '✓ 未发现股息转出消费记录' : '✗ 发现股息转出消费违规'),
    showIcon: true,
    closable: (false),
}));
const __VLS_150 = __VLS_149({
    title: "股息转出消费检查",
    type: (__VLS_ctx.dividendWithdrawalCheck ? 'success' : 'error'),
    description: (__VLS_ctx.dividendWithdrawalCheck ? '✓ 未发现股息转出消费记录' : '✗ 发现股息转出消费违规'),
    showIcon: true,
    closable: (false),
}, ...__VLS_functionalComponentArgsRest(__VLS_149));
var __VLS_147;
const __VLS_152 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_153 = __VLS_asFunctionalComponent(__VLS_152, new __VLS_152({
    span: (12),
}));
const __VLS_154 = __VLS_153({
    span: (12),
}, ...__VLS_functionalComponentArgsRest(__VLS_153));
__VLS_155.slots.default;
const __VLS_156 = {}.ElAlert;
/** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
// @ts-ignore
const __VLS_157 = __VLS_asFunctionalComponent(__VLS_156, new __VLS_156({
    title: "股息闲置检查",
    type: (__VLS_ctx.dividendIdleCheck ? 'success' : 'warning'),
    description: (__VLS_ctx.dividendIdleCheck ? '✓ 股息及时纳入再投资' : '⚠ 发现股息闲置未及时投资'),
    showIcon: true,
    closable: (false),
}));
const __VLS_158 = __VLS_157({
    title: "股息闲置检查",
    type: (__VLS_ctx.dividendIdleCheck ? 'success' : 'warning'),
    description: (__VLS_ctx.dividendIdleCheck ? '✓ 股息及时纳入再投资' : '⚠ 发现股息闲置未及时投资'),
    showIcon: true,
    closable: (false),
}, ...__VLS_functionalComponentArgsRest(__VLS_157));
var __VLS_155;
var __VLS_143;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "check-actions" },
    ...{ style: {} },
});
const __VLS_160 = {}.ElButton;
/** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
// @ts-ignore
const __VLS_161 = __VLS_asFunctionalComponent(__VLS_160, new __VLS_160({
    ...{ 'onClick': {} },
    type: "primary",
}));
const __VLS_162 = __VLS_161({
    ...{ 'onClick': {} },
    type: "primary",
}, ...__VLS_functionalComponentArgsRest(__VLS_161));
let __VLS_164;
let __VLS_165;
let __VLS_166;
const __VLS_167 = {
    onClick: (__VLS_ctx.runDisciplineCheck)
};
__VLS_163.slots.default;
const __VLS_168 = {}.ElIcon;
/** @type {[typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, ]} */ ;
// @ts-ignore
const __VLS_169 = __VLS_asFunctionalComponent(__VLS_168, new __VLS_168({}));
const __VLS_170 = __VLS_169({}, ...__VLS_functionalComponentArgsRest(__VLS_169));
__VLS_171.slots.default;
const __VLS_172 = {}.Refresh;
/** @type {[typeof __VLS_components.Refresh, ]} */ ;
// @ts-ignore
const __VLS_173 = __VLS_asFunctionalComponent(__VLS_172, new __VLS_172({}));
const __VLS_174 = __VLS_173({}, ...__VLS_functionalComponentArgsRest(__VLS_173));
var __VLS_171;
var __VLS_163;
const __VLS_176 = {}.ElButton;
/** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
// @ts-ignore
const __VLS_177 = __VLS_asFunctionalComponent(__VLS_176, new __VLS_176({
    ...{ 'onClick': {} },
    type: "info",
}));
const __VLS_178 = __VLS_177({
    ...{ 'onClick': {} },
    type: "info",
}, ...__VLS_functionalComponentArgsRest(__VLS_177));
let __VLS_180;
let __VLS_181;
let __VLS_182;
const __VLS_183 = {
    onClick: (__VLS_ctx.viewDisciplineReport)
};
__VLS_179.slots.default;
const __VLS_184 = {}.ElIcon;
/** @type {[typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, ]} */ ;
// @ts-ignore
const __VLS_185 = __VLS_asFunctionalComponent(__VLS_184, new __VLS_184({}));
const __VLS_186 = __VLS_185({}, ...__VLS_functionalComponentArgsRest(__VLS_185));
__VLS_187.slots.default;
const __VLS_188 = {}.Document;
/** @type {[typeof __VLS_components.Document, ]} */ ;
// @ts-ignore
const __VLS_189 = __VLS_asFunctionalComponent(__VLS_188, new __VLS_188({}));
const __VLS_190 = __VLS_189({}, ...__VLS_functionalComponentArgsRest(__VLS_189));
var __VLS_187;
var __VLS_179;
var __VLS_139;
const __VLS_192 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_193 = __VLS_asFunctionalComponent(__VLS_192, new __VLS_192({
    header: "股息历史记录",
    ...{ class: "dividend-history" },
    ...{ style: {} },
}));
const __VLS_194 = __VLS_193({
    header: "股息历史记录",
    ...{ class: "dividend-history" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_193));
__VLS_195.slots.default;
const __VLS_196 = {}.ElTable;
/** @type {[typeof __VLS_components.ElTable, typeof __VLS_components.elTable, typeof __VLS_components.ElTable, typeof __VLS_components.elTable, ]} */ ;
// @ts-ignore
const __VLS_197 = __VLS_asFunctionalComponent(__VLS_196, new __VLS_196({
    data: (__VLS_ctx.dividendHistory),
    ...{ style: {} },
}));
const __VLS_198 = __VLS_197({
    data: (__VLS_ctx.dividendHistory),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_197));
__VLS_199.slots.default;
const __VLS_200 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_201 = __VLS_asFunctionalComponent(__VLS_200, new __VLS_200({
    prop: "date",
    label: "发放日期",
    width: "120",
}));
const __VLS_202 = __VLS_201({
    prop: "date",
    label: "发放日期",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_201));
const __VLS_204 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_205 = __VLS_asFunctionalComponent(__VLS_204, new __VLS_204({
    prop: "etfCode",
    label: "ETF代码",
    width: "100",
}));
const __VLS_206 = __VLS_205({
    prop: "etfCode",
    label: "ETF代码",
    width: "100",
}, ...__VLS_functionalComponentArgsRest(__VLS_205));
const __VLS_208 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_209 = __VLS_asFunctionalComponent(__VLS_208, new __VLS_208({
    prop: "amount",
    label: "股息金额",
    width: "120",
}));
const __VLS_210 = __VLS_209({
    prop: "amount",
    label: "股息金额",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_209));
__VLS_211.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_211.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    (__VLS_ctx.formatAmount(row.amount));
}
var __VLS_211;
const __VLS_212 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_213 = __VLS_asFunctionalComponent(__VLS_212, new __VLS_212({
    prop: "reinvestmentDate",
    label: "再投资日期",
    width: "120",
}));
const __VLS_214 = __VLS_213({
    prop: "reinvestmentDate",
    label: "再投资日期",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_213));
const __VLS_216 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_217 = __VLS_asFunctionalComponent(__VLS_216, new __VLS_216({
    prop: "reinvestmentAmount",
    label: "再投资金额",
    width: "120",
}));
const __VLS_218 = __VLS_217({
    prop: "reinvestmentAmount",
    label: "再投资金额",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_217));
__VLS_219.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_219.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    (__VLS_ctx.formatAmount(row.reinvestmentAmount));
}
var __VLS_219;
const __VLS_220 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_221 = __VLS_asFunctionalComponent(__VLS_220, new __VLS_220({
    prop: "status",
    label: "状态",
    width: "100",
}));
const __VLS_222 = __VLS_221({
    prop: "status",
    label: "状态",
    width: "100",
}, ...__VLS_functionalComponentArgsRest(__VLS_221));
__VLS_223.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_223.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_224 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_225 = __VLS_asFunctionalComponent(__VLS_224, new __VLS_224({
        type: (__VLS_ctx.getStatusTagType(row.status)),
        size: "small",
    }));
    const __VLS_226 = __VLS_225({
        type: (__VLS_ctx.getStatusTagType(row.status)),
        size: "small",
    }, ...__VLS_functionalComponentArgsRest(__VLS_225));
    __VLS_227.slots.default;
    (row.status);
    var __VLS_227;
}
var __VLS_223;
const __VLS_228 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_229 = __VLS_asFunctionalComponent(__VLS_228, new __VLS_228({
    label: "详情",
    width: "80",
}));
const __VLS_230 = __VLS_229({
    label: "详情",
    width: "80",
}, ...__VLS_functionalComponentArgsRest(__VLS_229));
__VLS_231.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_231.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_232 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_233 = __VLS_asFunctionalComponent(__VLS_232, new __VLS_232({
        ...{ 'onClick': {} },
        link: true,
    }));
    const __VLS_234 = __VLS_233({
        ...{ 'onClick': {} },
        link: true,
    }, ...__VLS_functionalComponentArgsRest(__VLS_233));
    let __VLS_236;
    let __VLS_237;
    let __VLS_238;
    const __VLS_239 = {
        onClick: (...[$event]) => {
            __VLS_ctx.viewDividendDetail(row);
        }
    };
    __VLS_235.slots.default;
    var __VLS_235;
}
var __VLS_231;
var __VLS_199;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "pagination-container" },
    ...{ style: {} },
});
const __VLS_240 = {}.ElPagination;
/** @type {[typeof __VLS_components.ElPagination, typeof __VLS_components.elPagination, ]} */ ;
// @ts-ignore
const __VLS_241 = __VLS_asFunctionalComponent(__VLS_240, new __VLS_240({
    ...{ 'onCurrentChange': {} },
    currentPage: (__VLS_ctx.currentPage),
    pageSize: (__VLS_ctx.pageSize),
    total: (__VLS_ctx.totalRecords),
    layout: "total, prev, pager, next",
}));
const __VLS_242 = __VLS_241({
    ...{ 'onCurrentChange': {} },
    currentPage: (__VLS_ctx.currentPage),
    pageSize: (__VLS_ctx.pageSize),
    total: (__VLS_ctx.totalRecords),
    layout: "total, prev, pager, next",
}, ...__VLS_functionalComponentArgsRest(__VLS_241));
let __VLS_244;
let __VLS_245;
let __VLS_246;
const __VLS_247 = {
    onCurrentChange: (__VLS_ctx.handlePageChange)
};
var __VLS_243;
var __VLS_195;
var __VLS_3;
/** @type {__VLS_StyleScopedClasses['dividend-container']} */ ;
/** @type {__VLS_StyleScopedClasses['dividend-card']} */ ;
/** @type {__VLS_StyleScopedClasses['dividend-overview']} */ ;
/** @type {__VLS_StyleScopedClasses['dividend-stat']} */ ;
/** @type {__VLS_StyleScopedClasses['stat-value']} */ ;
/** @type {__VLS_StyleScopedClasses['stat-label']} */ ;
/** @type {__VLS_StyleScopedClasses['dividend-stat']} */ ;
/** @type {__VLS_StyleScopedClasses['stat-value']} */ ;
/** @type {__VLS_StyleScopedClasses['stat-label']} */ ;
/** @type {__VLS_StyleScopedClasses['stat-trend']} */ ;
/** @type {__VLS_StyleScopedClasses['dividend-stat']} */ ;
/** @type {__VLS_StyleScopedClasses['stat-value']} */ ;
/** @type {__VLS_StyleScopedClasses['stat-label']} */ ;
/** @type {__VLS_StyleScopedClasses['stat-comparison']} */ ;
/** @type {__VLS_StyleScopedClasses['dividend-stat']} */ ;
/** @type {__VLS_StyleScopedClasses['stat-value']} */ ;
/** @type {__VLS_StyleScopedClasses['stat-label']} */ ;
/** @type {__VLS_StyleScopedClasses['etf-distribution']} */ ;
/** @type {__VLS_StyleScopedClasses['reinvestment-process']} */ ;
/** @type {__VLS_StyleScopedClasses['process-explanation']} */ ;
/** @type {__VLS_StyleScopedClasses['discipline-check']} */ ;
/** @type {__VLS_StyleScopedClasses['check-actions']} */ ;
/** @type {__VLS_StyleScopedClasses['dividend-history']} */ ;
/** @type {__VLS_StyleScopedClasses['pagination-container']} */ ;
var __VLS_dollars;
const __VLS_self = (await import('vue')).defineComponent({
    setup() {
        return {
            annualDividend: annualDividend,
            quarterDividend: quarterDividend,
            quarterTrend: quarterTrend,
            dividendYield: dividendYield,
            reinvestmentStatus: reinvestmentStatus,
            etfDividendData: etfDividendData,
            dividendWithdrawalCheck: dividendWithdrawalCheck,
            dividendIdleCheck: dividendIdleCheck,
            dividendHistory: dividendHistory,
            currentPage: currentPage,
            pageSize: pageSize,
            totalRecords: totalRecords,
            reinvestmentStep: reinvestmentStep,
            annualProgress: annualProgress,
            formatAmount: formatAmount,
            getStatusTagType: getStatusTagType,
            viewDividendHistory: viewDividendHistory,
            runDisciplineCheck: runDisciplineCheck,
            viewDisciplineReport: viewDisciplineReport,
            viewDividendDetail: viewDividendDetail,
            handlePageChange: handlePageChange,
        };
    },
});
export default (await import('vue')).defineComponent({
    setup() {
        return {};
    },
});
; /* PartiallyEnd: #4569/main.vue */
