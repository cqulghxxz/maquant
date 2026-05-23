import { ref, onMounted } from 'vue';
import { ElMessage, ElMessageBox } from 'element-plus';
// 评估概览
const nextMonthlyCheck = ref('2024-02-01');
const monthlyCheckStatus = ref(false);
const nextAnnualEvaluation = ref('2024-12-30');
const annualEvaluationStatus = ref(false);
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
]);
// 月度检查
const monthlyCheckItems = ref([]);
// 年度评估
const annualEvaluationStep = ref(1);
const etfReview = ref([
    { code: '510330.XSHG', name: '沪深300ETF', scale: '800', trackingError: '0.05%', manager: '张三', reviewResult: '通过' },
    { code: '159915.XSHE', name: '创业板ETF', scale: '350', trackingError: '0.08%', manager: '李四', reviewResult: '通过' },
    { code: '510500.XSHG', name: '中证500ETF', scale: '280', trackingError: '0.06%', manager: '王五', reviewResult: '通过' },
    { code: '513100.XSHG', name: '纳指ETF', scale: '150', trackingError: '0.12%', manager: '赵六', reviewResult: '需关注' },
    { code: '159920.XSHE', name: '恒生ETF', scale: '90', trackingError: '0.09%', manager: '钱七', reviewResult: '通过' }
]);
const macroReview = ref({
    coreLogic: '成立',
    suggestion: ''
});
// 方法
const getHealthTagType = (status) => {
    const typeMap = {
        '正常': 'success',
        '需维护': 'warning',
        '异常': 'danger',
        '离线': 'info'
    };
    return typeMap[status] || 'info';
};
const performMonthlyCheck = () => {
    monthlyCheckStatus.value = true;
    ElMessage.success('月度检查已完成');
};
const performAnnualEvaluation = () => {
    annualEvaluationStatus.value = true;
    annualEvaluationStep.value = 1;
    ElMessage.success('年度评估已开始');
};
const checkComponent = (row) => {
    row.lastCheck = new Date().toISOString().split('T')[0];
    row.status = '正常';
    ElMessage.success(`${row.component}检查完成`);
};
const saveMonthlyCheck = () => {
    if (monthlyCheckItems.value.length === 0) {
        ElMessage.warning('请选择要检查的项目');
        return;
    }
    ElMessage.success('月度检查结果已保存');
};
const generateMonthlyReport = () => {
    ElMessage.info('月度报告生成中...');
};
const nextEvaluationStep = () => {
    if (annualEvaluationStep.value < 6) {
        annualEvaluationStep.value++;
    }
    else {
        ElMessage.success('年度评估已完成');
    }
};
const downloadTemplate = () => {
    ElMessage.info('开始下载标准化模板...');
};
const viewFailurePlan = () => {
    ElMessageBox.alert('系统失效完整预案：\n\n' +
        '1. 立即启用Excel标准化计算模板\n' +
        '2. 手动输入持仓数据和市场数据\n' +
        '3. 使用再平衡核心算法进行计算\n' +
        '4. 所有计算结果由两人复核\n' +
        '5. 严格按照手册规定执行操作\n' +
        '6. 记录所有手动操作过程', '系统失效预案');
};
onMounted(() => {
    console.log('定期评估页面已加载');
});
debugger; /* PartiallyEnd: #3632/scriptSetup.vue */
const __VLS_ctx = {};
let __VLS_components;
let __VLS_directives;
/** @type {__VLS_StyleScopedClasses['cycle-item']} */ ;
/** @type {__VLS_StyleScopedClasses['cycle-item']} */ ;
/** @type {__VLS_StyleScopedClasses['check-detail']} */ ;
/** @type {__VLS_StyleScopedClasses['check-detail']} */ ;
/** @type {__VLS_StyleScopedClasses['plan-content']} */ ;
// CSS variable injection 
// CSS variable injection end 
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "evaluation-container" },
});
const __VLS_0 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_1 = __VLS_asFunctionalComponent(__VLS_0, new __VLS_0({
    header: "定期评估与系统维护",
    ...{ class: "evaluation-card" },
}));
const __VLS_2 = __VLS_1({
    header: "定期评估与系统维护",
    ...{ class: "evaluation-card" },
}, ...__VLS_functionalComponentArgsRest(__VLS_1));
__VLS_3.slots.default;
const __VLS_4 = {}.ElRow;
/** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
// @ts-ignore
const __VLS_5 = __VLS_asFunctionalComponent(__VLS_4, new __VLS_4({
    gutter: (20),
    ...{ class: "evaluation-overview" },
}));
const __VLS_6 = __VLS_5({
    gutter: (20),
    ...{ class: "evaluation-overview" },
}, ...__VLS_functionalComponentArgsRest(__VLS_5));
__VLS_7.slots.default;
const __VLS_8 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_9 = __VLS_asFunctionalComponent(__VLS_8, new __VLS_8({
    span: (8),
}));
const __VLS_10 = __VLS_9({
    span: (8),
}, ...__VLS_functionalComponentArgsRest(__VLS_9));
__VLS_11.slots.default;
const __VLS_12 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_13 = __VLS_asFunctionalComponent(__VLS_12, new __VLS_12({
    shadow: "hover",
}));
const __VLS_14 = __VLS_13({
    shadow: "hover",
}, ...__VLS_functionalComponentArgsRest(__VLS_13));
__VLS_15.slots.default;
{
    const { header: __VLS_thisSlot } = __VLS_15.slots;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ style: {} },
    });
}
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "cycle-content" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "cycle-item" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
(__VLS_ctx.nextMonthlyCheck);
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
const __VLS_16 = {}.ElTag;
/** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
// @ts-ignore
const __VLS_17 = __VLS_asFunctionalComponent(__VLS_16, new __VLS_16({
    type: (__VLS_ctx.monthlyCheckStatus ? 'success' : 'warning'),
    size: "small",
}));
const __VLS_18 = __VLS_17({
    type: (__VLS_ctx.monthlyCheckStatus ? 'success' : 'warning'),
    size: "small",
}, ...__VLS_functionalComponentArgsRest(__VLS_17));
__VLS_19.slots.default;
(__VLS_ctx.monthlyCheckStatus ? '已完成' : '待检查');
var __VLS_19;
const __VLS_20 = {}.ElButton;
/** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
// @ts-ignore
const __VLS_21 = __VLS_asFunctionalComponent(__VLS_20, new __VLS_20({
    ...{ 'onClick': {} },
    type: "primary",
    size: "small",
    ...{ style: {} },
}));
const __VLS_22 = __VLS_21({
    ...{ 'onClick': {} },
    type: "primary",
    size: "small",
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_21));
let __VLS_24;
let __VLS_25;
let __VLS_26;
const __VLS_27 = {
    onClick: (__VLS_ctx.performMonthlyCheck)
};
__VLS_23.slots.default;
var __VLS_23;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "cycle-item" },
    ...{ style: {} },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
(__VLS_ctx.nextAnnualEvaluation);
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
const __VLS_28 = {}.ElTag;
/** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
// @ts-ignore
const __VLS_29 = __VLS_asFunctionalComponent(__VLS_28, new __VLS_28({
    type: (__VLS_ctx.annualEvaluationStatus ? 'success' : 'warning'),
    size: "small",
}));
const __VLS_30 = __VLS_29({
    type: (__VLS_ctx.annualEvaluationStatus ? 'success' : 'warning'),
    size: "small",
}, ...__VLS_functionalComponentArgsRest(__VLS_29));
__VLS_31.slots.default;
(__VLS_ctx.annualEvaluationStatus ? '已完成' : '待评估');
var __VLS_31;
const __VLS_32 = {}.ElButton;
/** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
// @ts-ignore
const __VLS_33 = __VLS_asFunctionalComponent(__VLS_32, new __VLS_32({
    ...{ 'onClick': {} },
    type: "primary",
    size: "small",
    ...{ style: {} },
}));
const __VLS_34 = __VLS_33({
    ...{ 'onClick': {} },
    type: "primary",
    size: "small",
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_33));
let __VLS_36;
let __VLS_37;
let __VLS_38;
const __VLS_39 = {
    onClick: (__VLS_ctx.performAnnualEvaluation)
};
__VLS_35.slots.default;
var __VLS_35;
var __VLS_15;
var __VLS_11;
const __VLS_40 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_41 = __VLS_asFunctionalComponent(__VLS_40, new __VLS_40({
    span: (16),
}));
const __VLS_42 = __VLS_41({
    span: (16),
}, ...__VLS_functionalComponentArgsRest(__VLS_41));
__VLS_43.slots.default;
const __VLS_44 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_45 = __VLS_asFunctionalComponent(__VLS_44, new __VLS_44({
    shadow: "hover",
}));
const __VLS_46 = __VLS_45({
    shadow: "hover",
}, ...__VLS_functionalComponentArgsRest(__VLS_45));
__VLS_47.slots.default;
{
    const { header: __VLS_thisSlot } = __VLS_47.slots;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ style: {} },
    });
}
const __VLS_48 = {}.ElTable;
/** @type {[typeof __VLS_components.ElTable, typeof __VLS_components.elTable, typeof __VLS_components.ElTable, typeof __VLS_components.elTable, ]} */ ;
// @ts-ignore
const __VLS_49 = __VLS_asFunctionalComponent(__VLS_48, new __VLS_48({
    data: (__VLS_ctx.systemHealth),
    ...{ style: {} },
}));
const __VLS_50 = __VLS_49({
    data: (__VLS_ctx.systemHealth),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_49));
__VLS_51.slots.default;
const __VLS_52 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_53 = __VLS_asFunctionalComponent(__VLS_52, new __VLS_52({
    prop: "component",
    label: "组件",
    width: "150",
}));
const __VLS_54 = __VLS_53({
    prop: "component",
    label: "组件",
    width: "150",
}, ...__VLS_functionalComponentArgsRest(__VLS_53));
const __VLS_56 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_57 = __VLS_asFunctionalComponent(__VLS_56, new __VLS_56({
    prop: "status",
    label: "状态",
    width: "100",
}));
const __VLS_58 = __VLS_57({
    prop: "status",
    label: "状态",
    width: "100",
}, ...__VLS_functionalComponentArgsRest(__VLS_57));
__VLS_59.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_59.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_60 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_61 = __VLS_asFunctionalComponent(__VLS_60, new __VLS_60({
        type: (__VLS_ctx.getHealthTagType(row.status)),
        size: "small",
    }));
    const __VLS_62 = __VLS_61({
        type: (__VLS_ctx.getHealthTagType(row.status)),
        size: "small",
    }, ...__VLS_functionalComponentArgsRest(__VLS_61));
    __VLS_63.slots.default;
    (row.status);
    var __VLS_63;
}
var __VLS_59;
const __VLS_64 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_65 = __VLS_asFunctionalComponent(__VLS_64, new __VLS_64({
    prop: "lastCheck",
    label: "最后检查",
    width: "120",
}));
const __VLS_66 = __VLS_65({
    prop: "lastCheck",
    label: "最后检查",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_65));
const __VLS_68 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_69 = __VLS_asFunctionalComponent(__VLS_68, new __VLS_68({
    prop: "details",
    label: "详情",
}));
const __VLS_70 = __VLS_69({
    prop: "details",
    label: "详情",
}, ...__VLS_functionalComponentArgsRest(__VLS_69));
const __VLS_72 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_73 = __VLS_asFunctionalComponent(__VLS_72, new __VLS_72({
    label: "操作",
    width: "100",
}));
const __VLS_74 = __VLS_73({
    label: "操作",
    width: "100",
}, ...__VLS_functionalComponentArgsRest(__VLS_73));
__VLS_75.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_75.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_76 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_77 = __VLS_asFunctionalComponent(__VLS_76, new __VLS_76({
        ...{ 'onClick': {} },
        size: "small",
    }));
    const __VLS_78 = __VLS_77({
        ...{ 'onClick': {} },
        size: "small",
    }, ...__VLS_functionalComponentArgsRest(__VLS_77));
    let __VLS_80;
    let __VLS_81;
    let __VLS_82;
    const __VLS_83 = {
        onClick: (...[$event]) => {
            __VLS_ctx.checkComponent(row);
        }
    };
    __VLS_79.slots.default;
    var __VLS_79;
}
var __VLS_75;
var __VLS_51;
var __VLS_47;
var __VLS_43;
var __VLS_7;
const __VLS_84 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_85 = __VLS_asFunctionalComponent(__VLS_84, new __VLS_84({
    header: "月度检查内容",
    ...{ class: "monthly-check" },
    ...{ style: {} },
}));
const __VLS_86 = __VLS_85({
    header: "月度检查内容",
    ...{ class: "monthly-check" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_85));
__VLS_87.slots.default;
const __VLS_88 = {}.ElCheckboxGroup;
/** @type {[typeof __VLS_components.ElCheckboxGroup, typeof __VLS_components.elCheckboxGroup, typeof __VLS_components.ElCheckboxGroup, typeof __VLS_components.elCheckboxGroup, ]} */ ;
// @ts-ignore
const __VLS_89 = __VLS_asFunctionalComponent(__VLS_88, new __VLS_88({
    modelValue: (__VLS_ctx.monthlyCheckItems),
}));
const __VLS_90 = __VLS_89({
    modelValue: (__VLS_ctx.monthlyCheckItems),
}, ...__VLS_functionalComponentArgsRest(__VLS_89));
__VLS_91.slots.default;
const __VLS_92 = {}.ElRow;
/** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
// @ts-ignore
const __VLS_93 = __VLS_asFunctionalComponent(__VLS_92, new __VLS_92({
    gutter: (20),
}));
const __VLS_94 = __VLS_93({
    gutter: (20),
}, ...__VLS_functionalComponentArgsRest(__VLS_93));
__VLS_95.slots.default;
const __VLS_96 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_97 = __VLS_asFunctionalComponent(__VLS_96, new __VLS_96({
    span: (12),
}));
const __VLS_98 = __VLS_97({
    span: (12),
}, ...__VLS_functionalComponentArgsRest(__VLS_97));
__VLS_99.slots.default;
const __VLS_100 = {}.ElCheckbox;
/** @type {[typeof __VLS_components.ElCheckbox, typeof __VLS_components.elCheckbox, ]} */ ;
// @ts-ignore
const __VLS_101 = __VLS_asFunctionalComponent(__VLS_100, new __VLS_100({
    label: "泡沫止盈阀条件核查",
    value: "bubbleValve",
}));
const __VLS_102 = __VLS_101({
    label: "泡沫止盈阀条件核查",
    value: "bubbleValve",
}, ...__VLS_functionalComponentArgsRest(__VLS_101));
if (__VLS_ctx.monthlyCheckItems.includes('bubbleValve')) {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "check-detail" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.ul, __VLS_intrinsicElements.ul)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
}
var __VLS_99;
const __VLS_104 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_105 = __VLS_asFunctionalComponent(__VLS_104, new __VLS_104({
    span: (12),
}));
const __VLS_106 = __VLS_105({
    span: (12),
}, ...__VLS_functionalComponentArgsRest(__VLS_105));
__VLS_107.slots.default;
const __VLS_108 = {}.ElCheckbox;
/** @type {[typeof __VLS_components.ElCheckbox, typeof __VLS_components.elCheckbox, ]} */ ;
// @ts-ignore
const __VLS_109 = __VLS_asFunctionalComponent(__VLS_108, new __VLS_108({
    label: "数据源稳定性检查",
    value: "dataSource",
}));
const __VLS_110 = __VLS_109({
    label: "数据源稳定性检查",
    value: "dataSource",
}, ...__VLS_functionalComponentArgsRest(__VLS_109));
if (__VLS_ctx.monthlyCheckItems.includes('dataSource')) {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "check-detail" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.ul, __VLS_intrinsicElements.ul)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
}
var __VLS_107;
var __VLS_95;
const __VLS_112 = {}.ElRow;
/** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
// @ts-ignore
const __VLS_113 = __VLS_asFunctionalComponent(__VLS_112, new __VLS_112({
    gutter: (20),
    ...{ style: {} },
}));
const __VLS_114 = __VLS_113({
    gutter: (20),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_113));
__VLS_115.slots.default;
const __VLS_116 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_117 = __VLS_asFunctionalComponent(__VLS_116, new __VLS_116({
    span: (12),
}));
const __VLS_118 = __VLS_117({
    span: (12),
}, ...__VLS_functionalComponentArgsRest(__VLS_117));
__VLS_119.slots.default;
const __VLS_120 = {}.ElCheckbox;
/** @type {[typeof __VLS_components.ElCheckbox, typeof __VLS_components.elCheckbox, ]} */ ;
// @ts-ignore
const __VLS_121 = __VLS_asFunctionalComponent(__VLS_120, new __VLS_120({
    label: "微信推送服务检查",
    value: "wechatPush",
}));
const __VLS_122 = __VLS_121({
    label: "微信推送服务检查",
    value: "wechatPush",
}, ...__VLS_functionalComponentArgsRest(__VLS_121));
if (__VLS_ctx.monthlyCheckItems.includes('wechatPush')) {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "check-detail" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.ul, __VLS_intrinsicElements.ul)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
}
var __VLS_119;
const __VLS_124 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_125 = __VLS_asFunctionalComponent(__VLS_124, new __VLS_124({
    span: (12),
}));
const __VLS_126 = __VLS_125({
    span: (12),
}, ...__VLS_functionalComponentArgsRest(__VLS_125));
__VLS_127.slots.default;
const __VLS_128 = {}.ElCheckbox;
/** @type {[typeof __VLS_components.ElCheckbox, typeof __VLS_components.elCheckbox, ]} */ ;
// @ts-ignore
const __VLS_129 = __VLS_asFunctionalComponent(__VLS_128, new __VLS_128({
    label: "系统日志分析",
    value: "systemLogs",
}));
const __VLS_130 = __VLS_129({
    label: "系统日志分析",
    value: "systemLogs",
}, ...__VLS_functionalComponentArgsRest(__VLS_129));
if (__VLS_ctx.monthlyCheckItems.includes('systemLogs')) {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "check-detail" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.ul, __VLS_intrinsicElements.ul)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
}
var __VLS_127;
var __VLS_115;
var __VLS_91;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "check-actions" },
    ...{ style: {} },
});
const __VLS_132 = {}.ElButton;
/** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
// @ts-ignore
const __VLS_133 = __VLS_asFunctionalComponent(__VLS_132, new __VLS_132({
    ...{ 'onClick': {} },
    type: "primary",
}));
const __VLS_134 = __VLS_133({
    ...{ 'onClick': {} },
    type: "primary",
}, ...__VLS_functionalComponentArgsRest(__VLS_133));
let __VLS_136;
let __VLS_137;
let __VLS_138;
const __VLS_139 = {
    onClick: (__VLS_ctx.saveMonthlyCheck)
};
__VLS_135.slots.default;
var __VLS_135;
const __VLS_140 = {}.ElButton;
/** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
// @ts-ignore
const __VLS_141 = __VLS_asFunctionalComponent(__VLS_140, new __VLS_140({
    ...{ 'onClick': {} },
}));
const __VLS_142 = __VLS_141({
    ...{ 'onClick': {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_141));
let __VLS_144;
let __VLS_145;
let __VLS_146;
const __VLS_147 = {
    onClick: (__VLS_ctx.generateMonthlyReport)
};
__VLS_143.slots.default;
var __VLS_143;
var __VLS_87;
const __VLS_148 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_149 = __VLS_asFunctionalComponent(__VLS_148, new __VLS_148({
    header: "年度评估内容",
    ...{ class: "annual-evaluation" },
    ...{ style: {} },
}));
const __VLS_150 = __VLS_149({
    header: "年度评估内容",
    ...{ class: "annual-evaluation" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_149));
__VLS_151.slots.default;
const __VLS_152 = {}.ElSteps;
/** @type {[typeof __VLS_components.ElSteps, typeof __VLS_components.elSteps, typeof __VLS_components.ElSteps, typeof __VLS_components.elSteps, ]} */ ;
// @ts-ignore
const __VLS_153 = __VLS_asFunctionalComponent(__VLS_152, new __VLS_152({
    active: (__VLS_ctx.annualEvaluationStep),
    alignCenter: true,
}));
const __VLS_154 = __VLS_153({
    active: (__VLS_ctx.annualEvaluationStep),
    alignCenter: true,
}, ...__VLS_functionalComponentArgsRest(__VLS_153));
__VLS_155.slots.default;
const __VLS_156 = {}.ElStep;
/** @type {[typeof __VLS_components.ElStep, typeof __VLS_components.elStep, ]} */ ;
// @ts-ignore
const __VLS_157 = __VLS_asFunctionalComponent(__VLS_156, new __VLS_156({
    title: "资产标的审视",
    description: "审查ETF规模、跟踪误差等",
}));
const __VLS_158 = __VLS_157({
    title: "资产标的审视",
    description: "审查ETF规模、跟踪误差等",
}, ...__VLS_functionalComponentArgsRest(__VLS_157));
const __VLS_160 = {}.ElStep;
/** @type {[typeof __VLS_components.ElStep, typeof __VLS_components.elStep, ]} */ ;
// @ts-ignore
const __VLS_161 = __VLS_asFunctionalComponent(__VLS_160, new __VLS_160({
    title: "宏观逻辑评估",
    description: "评估投资逻辑是否成立",
}));
const __VLS_162 = __VLS_161({
    title: "宏观逻辑评估",
    description: "评估投资逻辑是否成立",
}, ...__VLS_functionalComponentArgsRest(__VLS_161));
const __VLS_164 = {}.ElStep;
/** @type {[typeof __VLS_components.ElStep, typeof __VLS_components.elStep, ]} */ ;
// @ts-ignore
const __VLS_165 = __VLS_asFunctionalComponent(__VLS_164, new __VLS_164({
    title: "个人情况审查",
    description: "收入、健康状况等影响评估",
}));
const __VLS_166 = __VLS_165({
    title: "个人情况审查",
    description: "收入、健康状况等影响评估",
}, ...__VLS_functionalComponentArgsRest(__VLS_165));
const __VLS_168 = {}.ElStep;
/** @type {[typeof __VLS_components.ElStep, typeof __VLS_components.elStep, ]} */ ;
// @ts-ignore
const __VLS_169 = __VLS_asFunctionalComponent(__VLS_168, new __VLS_168({
    title: "规则执行复盘",
    description: "检查全年风控触发情况",
}));
const __VLS_170 = __VLS_169({
    title: "规则执行复盘",
    description: "检查全年风控触发情况",
}, ...__VLS_functionalComponentArgsRest(__VLS_169));
const __VLS_172 = {}.ElStep;
/** @type {[typeof __VLS_components.ElStep, typeof __VLS_components.elStep, ]} */ ;
// @ts-ignore
const __VLS_173 = __VLS_asFunctionalComponent(__VLS_172, new __VLS_172({
    title: "附属策略审查",
    description: "评估网格策略等有效性",
}));
const __VLS_174 = __VLS_173({
    title: "附属策略审查",
    description: "评估网格策略等有效性",
}, ...__VLS_functionalComponentArgsRest(__VLS_173));
const __VLS_176 = {}.ElStep;
/** @type {[typeof __VLS_components.ElStep, typeof __VLS_components.elStep, ]} */ ;
// @ts-ignore
const __VLS_177 = __VLS_asFunctionalComponent(__VLS_176, new __VLS_176({
    title: "系统维护校准",
    description: "数据源一致性检查",
}));
const __VLS_178 = __VLS_177({
    title: "系统维护校准",
    description: "数据源一致性检查",
}, ...__VLS_functionalComponentArgsRest(__VLS_177));
var __VLS_155;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "evaluation-content" },
    ...{ style: {} },
});
if (__VLS_ctx.annualEvaluationStep === 1) {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
    const __VLS_180 = {}.ElTable;
    /** @type {[typeof __VLS_components.ElTable, typeof __VLS_components.elTable, typeof __VLS_components.ElTable, typeof __VLS_components.elTable, ]} */ ;
    // @ts-ignore
    const __VLS_181 = __VLS_asFunctionalComponent(__VLS_180, new __VLS_180({
        data: (__VLS_ctx.etfReview),
        ...{ style: {} },
    }));
    const __VLS_182 = __VLS_181({
        data: (__VLS_ctx.etfReview),
        ...{ style: {} },
    }, ...__VLS_functionalComponentArgsRest(__VLS_181));
    __VLS_183.slots.default;
    const __VLS_184 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_185 = __VLS_asFunctionalComponent(__VLS_184, new __VLS_184({
        prop: "code",
        label: "ETF代码",
        width: "120",
    }));
    const __VLS_186 = __VLS_185({
        prop: "code",
        label: "ETF代码",
        width: "120",
    }, ...__VLS_functionalComponentArgsRest(__VLS_185));
    const __VLS_188 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_189 = __VLS_asFunctionalComponent(__VLS_188, new __VLS_188({
        prop: "name",
        label: "名称",
        width: "150",
    }));
    const __VLS_190 = __VLS_189({
        prop: "name",
        label: "名称",
        width: "150",
    }, ...__VLS_functionalComponentArgsRest(__VLS_189));
    const __VLS_192 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_193 = __VLS_asFunctionalComponent(__VLS_192, new __VLS_192({
        prop: "scale",
        label: "规模(亿元)",
    }));
    const __VLS_194 = __VLS_193({
        prop: "scale",
        label: "规模(亿元)",
    }, ...__VLS_functionalComponentArgsRest(__VLS_193));
    const __VLS_196 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_197 = __VLS_asFunctionalComponent(__VLS_196, new __VLS_196({
        prop: "trackingError",
        label: "跟踪误差",
    }));
    const __VLS_198 = __VLS_197({
        prop: "trackingError",
        label: "跟踪误差",
    }, ...__VLS_functionalComponentArgsRest(__VLS_197));
    const __VLS_200 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_201 = __VLS_asFunctionalComponent(__VLS_200, new __VLS_200({
        prop: "manager",
        label: "基金经理",
    }));
    const __VLS_202 = __VLS_201({
        prop: "manager",
        label: "基金经理",
    }, ...__VLS_functionalComponentArgsRest(__VLS_201));
    const __VLS_204 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_205 = __VLS_asFunctionalComponent(__VLS_204, new __VLS_204({
        label: "评估结果",
        width: "100",
    }));
    const __VLS_206 = __VLS_205({
        label: "评估结果",
        width: "100",
    }, ...__VLS_functionalComponentArgsRest(__VLS_205));
    __VLS_207.slots.default;
    {
        const { default: __VLS_thisSlot } = __VLS_207.slots;
        const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
        const __VLS_208 = {}.ElTag;
        /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
        // @ts-ignore
        const __VLS_209 = __VLS_asFunctionalComponent(__VLS_208, new __VLS_208({
            type: (row.reviewResult === '通过' ? 'success' : 'warning'),
            size: "small",
        }));
        const __VLS_210 = __VLS_209({
            type: (row.reviewResult === '通过' ? 'success' : 'warning'),
            size: "small",
        }, ...__VLS_functionalComponentArgsRest(__VLS_209));
        __VLS_211.slots.default;
        (row.reviewResult);
        var __VLS_211;
    }
    var __VLS_207;
    var __VLS_183;
}
if (__VLS_ctx.annualEvaluationStep === 2) {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
    const __VLS_212 = {}.ElForm;
    /** @type {[typeof __VLS_components.ElForm, typeof __VLS_components.elForm, typeof __VLS_components.ElForm, typeof __VLS_components.elForm, ]} */ ;
    // @ts-ignore
    const __VLS_213 = __VLS_asFunctionalComponent(__VLS_212, new __VLS_212({
        model: (__VLS_ctx.macroReview),
        labelWidth: "120px",
        ...{ style: {} },
    }));
    const __VLS_214 = __VLS_213({
        model: (__VLS_ctx.macroReview),
        labelWidth: "120px",
        ...{ style: {} },
    }, ...__VLS_functionalComponentArgsRest(__VLS_213));
    __VLS_215.slots.default;
    const __VLS_216 = {}.ElFormItem;
    /** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
    // @ts-ignore
    const __VLS_217 = __VLS_asFunctionalComponent(__VLS_216, new __VLS_216({
        label: "核心逻辑是否成立",
    }));
    const __VLS_218 = __VLS_217({
        label: "核心逻辑是否成立",
    }, ...__VLS_functionalComponentArgsRest(__VLS_217));
    __VLS_219.slots.default;
    const __VLS_220 = {}.ElRadioGroup;
    /** @type {[typeof __VLS_components.ElRadioGroup, typeof __VLS_components.elRadioGroup, typeof __VLS_components.ElRadioGroup, typeof __VLS_components.elRadioGroup, ]} */ ;
    // @ts-ignore
    const __VLS_221 = __VLS_asFunctionalComponent(__VLS_220, new __VLS_220({
        modelValue: (__VLS_ctx.macroReview.coreLogic),
    }));
    const __VLS_222 = __VLS_221({
        modelValue: (__VLS_ctx.macroReview.coreLogic),
    }, ...__VLS_functionalComponentArgsRest(__VLS_221));
    __VLS_223.slots.default;
    const __VLS_224 = {}.ElRadio;
    /** @type {[typeof __VLS_components.ElRadio, typeof __VLS_components.elRadio, typeof __VLS_components.ElRadio, typeof __VLS_components.elRadio, ]} */ ;
    // @ts-ignore
    const __VLS_225 = __VLS_asFunctionalComponent(__VLS_224, new __VLS_224({
        value: "成立",
    }));
    const __VLS_226 = __VLS_225({
        value: "成立",
    }, ...__VLS_functionalComponentArgsRest(__VLS_225));
    __VLS_227.slots.default;
    var __VLS_227;
    const __VLS_228 = {}.ElRadio;
    /** @type {[typeof __VLS_components.ElRadio, typeof __VLS_components.elRadio, typeof __VLS_components.ElRadio, typeof __VLS_components.elRadio, ]} */ ;
    // @ts-ignore
    const __VLS_229 = __VLS_asFunctionalComponent(__VLS_228, new __VLS_228({
        value: "需调整",
    }));
    const __VLS_230 = __VLS_229({
        value: "需调整",
    }, ...__VLS_functionalComponentArgsRest(__VLS_229));
    __VLS_231.slots.default;
    var __VLS_231;
    const __VLS_232 = {}.ElRadio;
    /** @type {[typeof __VLS_components.ElRadio, typeof __VLS_components.elRadio, typeof __VLS_components.ElRadio, typeof __VLS_components.elRadio, ]} */ ;
    // @ts-ignore
    const __VLS_233 = __VLS_asFunctionalComponent(__VLS_232, new __VLS_232({
        value: "不成立",
    }));
    const __VLS_234 = __VLS_233({
        value: "不成立",
    }, ...__VLS_functionalComponentArgsRest(__VLS_233));
    __VLS_235.slots.default;
    var __VLS_235;
    var __VLS_223;
    var __VLS_219;
    const __VLS_236 = {}.ElFormItem;
    /** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
    // @ts-ignore
    const __VLS_237 = __VLS_asFunctionalComponent(__VLS_236, new __VLS_236({
        label: "调整建议",
    }));
    const __VLS_238 = __VLS_237({
        label: "调整建议",
    }, ...__VLS_functionalComponentArgsRest(__VLS_237));
    __VLS_239.slots.default;
    const __VLS_240 = {}.ElInput;
    /** @type {[typeof __VLS_components.ElInput, typeof __VLS_components.elInput, ]} */ ;
    // @ts-ignore
    const __VLS_241 = __VLS_asFunctionalComponent(__VLS_240, new __VLS_240({
        modelValue: (__VLS_ctx.macroReview.suggestion),
        type: "textarea",
        rows: (3),
        placeholder: "如有调整建议请详细说明",
    }));
    const __VLS_242 = __VLS_241({
        modelValue: (__VLS_ctx.macroReview.suggestion),
        type: "textarea",
        rows: (3),
        placeholder: "如有调整建议请详细说明",
    }, ...__VLS_functionalComponentArgsRest(__VLS_241));
    var __VLS_239;
    var __VLS_215;
}
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "evaluation-actions" },
    ...{ style: {} },
});
if (__VLS_ctx.annualEvaluationStep > 1) {
    const __VLS_244 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_245 = __VLS_asFunctionalComponent(__VLS_244, new __VLS_244({
        ...{ 'onClick': {} },
    }));
    const __VLS_246 = __VLS_245({
        ...{ 'onClick': {} },
    }, ...__VLS_functionalComponentArgsRest(__VLS_245));
    let __VLS_248;
    let __VLS_249;
    let __VLS_250;
    const __VLS_251 = {
        onClick: (...[$event]) => {
            if (!(__VLS_ctx.annualEvaluationStep > 1))
                return;
            __VLS_ctx.annualEvaluationStep--;
        }
    };
    __VLS_247.slots.default;
    var __VLS_247;
}
const __VLS_252 = {}.ElButton;
/** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
// @ts-ignore
const __VLS_253 = __VLS_asFunctionalComponent(__VLS_252, new __VLS_252({
    ...{ 'onClick': {} },
    type: "primary",
    disabled: (__VLS_ctx.annualEvaluationStep === 6),
}));
const __VLS_254 = __VLS_253({
    ...{ 'onClick': {} },
    type: "primary",
    disabled: (__VLS_ctx.annualEvaluationStep === 6),
}, ...__VLS_functionalComponentArgsRest(__VLS_253));
let __VLS_256;
let __VLS_257;
let __VLS_258;
const __VLS_259 = {
    onClick: (__VLS_ctx.nextEvaluationStep)
};
__VLS_255.slots.default;
(__VLS_ctx.annualEvaluationStep === 6 ? '完成评估' : '下一步');
var __VLS_255;
var __VLS_151;
const __VLS_260 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_261 = __VLS_asFunctionalComponent(__VLS_260, new __VLS_260({
    header: "系统失效预案",
    ...{ class: "failure-plan" },
    ...{ style: {} },
}));
const __VLS_262 = __VLS_261({
    header: "系统失效预案",
    ...{ class: "failure-plan" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_261));
__VLS_263.slots.default;
const __VLS_264 = {}.ElAlert;
/** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
// @ts-ignore
const __VLS_265 = __VLS_asFunctionalComponent(__VLS_264, new __VLS_264({
    title: "重要：系统失效时的备用方案",
    type: "warning",
    description: "若MAQuant及微信推送服务因技术原因长期无法使用，应立即启用备用方案",
    showIcon: true,
    closable: (false),
}));
const __VLS_266 = __VLS_265({
    title: "重要：系统失效时的备用方案",
    type: "warning",
    description: "若MAQuant及微信推送服务因技术原因长期无法使用，应立即启用备用方案",
    showIcon: true,
    closable: (false),
}, ...__VLS_functionalComponentArgsRest(__VLS_265));
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "plan-content" },
    ...{ style: {} },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.ol, __VLS_intrinsicElements.ol)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "plan-actions" },
    ...{ style: {} },
});
const __VLS_268 = {}.ElButton;
/** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
// @ts-ignore
const __VLS_269 = __VLS_asFunctionalComponent(__VLS_268, new __VLS_268({
    ...{ 'onClick': {} },
    type: "warning",
}));
const __VLS_270 = __VLS_269({
    ...{ 'onClick': {} },
    type: "warning",
}, ...__VLS_functionalComponentArgsRest(__VLS_269));
let __VLS_272;
let __VLS_273;
let __VLS_274;
const __VLS_275 = {
    onClick: (__VLS_ctx.downloadTemplate)
};
__VLS_271.slots.default;
const __VLS_276 = {}.ElIcon;
/** @type {[typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, ]} */ ;
// @ts-ignore
const __VLS_277 = __VLS_asFunctionalComponent(__VLS_276, new __VLS_276({}));
const __VLS_278 = __VLS_277({}, ...__VLS_functionalComponentArgsRest(__VLS_277));
__VLS_279.slots.default;
const __VLS_280 = {}.Download;
/** @type {[typeof __VLS_components.Download, ]} */ ;
// @ts-ignore
const __VLS_281 = __VLS_asFunctionalComponent(__VLS_280, new __VLS_280({}));
const __VLS_282 = __VLS_281({}, ...__VLS_functionalComponentArgsRest(__VLS_281));
var __VLS_279;
var __VLS_271;
const __VLS_284 = {}.ElButton;
/** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
// @ts-ignore
const __VLS_285 = __VLS_asFunctionalComponent(__VLS_284, new __VLS_284({
    ...{ 'onClick': {} },
}));
const __VLS_286 = __VLS_285({
    ...{ 'onClick': {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_285));
let __VLS_288;
let __VLS_289;
let __VLS_290;
const __VLS_291 = {
    onClick: (__VLS_ctx.viewFailurePlan)
};
__VLS_287.slots.default;
var __VLS_287;
var __VLS_263;
var __VLS_3;
/** @type {__VLS_StyleScopedClasses['evaluation-container']} */ ;
/** @type {__VLS_StyleScopedClasses['evaluation-card']} */ ;
/** @type {__VLS_StyleScopedClasses['evaluation-overview']} */ ;
/** @type {__VLS_StyleScopedClasses['cycle-content']} */ ;
/** @type {__VLS_StyleScopedClasses['cycle-item']} */ ;
/** @type {__VLS_StyleScopedClasses['cycle-item']} */ ;
/** @type {__VLS_StyleScopedClasses['monthly-check']} */ ;
/** @type {__VLS_StyleScopedClasses['check-detail']} */ ;
/** @type {__VLS_StyleScopedClasses['check-detail']} */ ;
/** @type {__VLS_StyleScopedClasses['check-detail']} */ ;
/** @type {__VLS_StyleScopedClasses['check-detail']} */ ;
/** @type {__VLS_StyleScopedClasses['check-actions']} */ ;
/** @type {__VLS_StyleScopedClasses['annual-evaluation']} */ ;
/** @type {__VLS_StyleScopedClasses['evaluation-content']} */ ;
/** @type {__VLS_StyleScopedClasses['evaluation-actions']} */ ;
/** @type {__VLS_StyleScopedClasses['failure-plan']} */ ;
/** @type {__VLS_StyleScopedClasses['plan-content']} */ ;
/** @type {__VLS_StyleScopedClasses['plan-actions']} */ ;
var __VLS_dollars;
const __VLS_self = (await import('vue')).defineComponent({
    setup() {
        return {
            nextMonthlyCheck: nextMonthlyCheck,
            monthlyCheckStatus: monthlyCheckStatus,
            nextAnnualEvaluation: nextAnnualEvaluation,
            annualEvaluationStatus: annualEvaluationStatus,
            systemHealth: systemHealth,
            monthlyCheckItems: monthlyCheckItems,
            annualEvaluationStep: annualEvaluationStep,
            etfReview: etfReview,
            macroReview: macroReview,
            getHealthTagType: getHealthTagType,
            performMonthlyCheck: performMonthlyCheck,
            performAnnualEvaluation: performAnnualEvaluation,
            checkComponent: checkComponent,
            saveMonthlyCheck: saveMonthlyCheck,
            generateMonthlyReport: generateMonthlyReport,
            nextEvaluationStep: nextEvaluationStep,
            downloadTemplate: downloadTemplate,
            viewFailurePlan: viewFailurePlan,
        };
    },
});
export default (await import('vue')).defineComponent({
    setup() {
        return {};
    },
});
; /* PartiallyEnd: #4569/main.vue */
