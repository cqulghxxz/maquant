import { ref, computed, onMounted } from 'vue';
import { ElMessage, ElMessageBox } from 'element-plus';
// 信号等级定义
const signalLevels = ref([
    {
        level: 'L1',
        name: '紧急动用本金信号',
        trigger: '附录二 2.5节',
        priorityValue: 5,
        priority: '最高',
        action: '暂停一切其他投资操作'
    },
    {
        level: 'L2',
        name: '极端情况安全阀信号',
        trigger: '第六章 6.2节',
        priorityValue: 4,
        priority: '极高',
        action: '必须立即执行，防止不可逆损失'
    },
    {
        level: 'L3',
        name: '阈值再平衡信号',
        trigger: '第四章 4.1节',
        priorityValue: 3,
        priority: '高',
        action: '下一个交易日执行，维持组合结构'
    },
    {
        level: 'L4',
        name: '定时再平衡信号',
        trigger: '第四章 4.2 & 4.3节',
        priorityValue: 2,
        priority: '常规',
        action: '按计划执行，系统性复位'
    },
    {
        level: 'L5',
        name: '回撤预警信号',
        trigger: '第六章 6.1节',
        priorityValue: 1,
        priority: '提示',
        action: '无需直接操作，需高度重视'
    }
]);
// 当前活跃信号（模拟数据）
const activeSignals = ref([
    { level: 'L3', name: '阈值再平衡信号', description: '510330.XSHG权重突破容忍区间' },
    { level: 'L4', name: '季度定投信号', description: '4月1日季度定投执行' }
]);
// 冲突裁决结果
const finalSignal = ref({
    level: 'L3',
    name: '阈值再平衡信号',
    description: '根据高等级优先原则，L3信号优先于L4信号执行'
});
const appliedRules = ref([
    '高等级优先原则：L3信号优先级高于L4信号',
    '风险优先原则：维持组合结构风险控制优先于常规维护'
]);
// 冲突模拟
const simulation = ref({
    scenario: '',
    result: null
});
const activeRules = ref(['1', '2', '3']);
// 计算属性
const hasActiveSignals = computed(() => activeSignals.value.length > 0);
const activeSignalsCount = computed(() => activeSignals.value.length);
const highestPrioritySignal = computed(() => {
    return activeSignals.value.reduce((highest, current) => {
        const currentLevel = parseInt(current.level.replace('L', ''));
        const highestLevel = parseInt(highest.level.replace('L', ''));
        return currentLevel < highestLevel ? current : highest;
    });
});
// 方法
const getLevelTagType = (level) => {
    const typeMap = {
        'L1': 'danger',
        'L2': 'danger',
        'L3': 'warning',
        'L4': 'info',
        'L5': 'success'
    };
    return typeMap[level] || 'info';
};
const getHighestSignalAlertType = () => {
    const levelMap = {
        'L1': 'error',
        'L2': 'warning',
        'L3': 'info',
        'L4': 'success',
        'L5': 'success'
    };
    return levelMap[highestPrioritySignal.value.level] || 'info';
};
const executeFinalSignal = async () => {
    try {
        await ElMessageBox.confirm(`确认执行最终信号：${finalSignal.value.level} - ${finalSignal.value.name}？`, '确认执行', {
            confirmButtonText: '确认执行',
            cancelButtonText: '取消',
            type: 'warning'
        });
        ElMessage.success('信号执行中...');
    }
    catch (error) {
        ElMessage.info('执行已取消');
    }
};
const reviewConflictDetails = () => {
    ElMessageBox.alert(`冲突详情分析：\n\n` +
        `活跃信号：${activeSignals.value.map(s => `${s.level}-${s.name}`).join(', ')}\n` +
        `裁决结果：${finalSignal.value.level}优先执行\n` +
        `裁决依据：${appliedRules.value.join('; ')}`, '冲突详情');
};
const refreshSignalStatus = () => {
    ElMessage.info('信号状态已刷新');
};
const runSimulation = () => {
    if (!simulation.value.scenario) {
        ElMessage.warning('请选择模拟场景');
        return;
    }
    const scenarios = {
        'l1_vs_l2': {
            title: 'L1绝对优先',
            type: 'error',
            description: 'L1信号（紧急动用本金）优先于所有其他信号，包括L2安全阀信号'
        },
        'l2_vs_l3': {
            title: 'L2优先执行',
            type: 'warning',
            description: 'L2安全阀信号执行后，重新计算L3阈值再平衡信号'
        },
        'l3_vs_l4': {
            title: 'L3优先执行',
            type: 'info',
            description: 'L3阈值再平衡优先于L4定时再平衡，执行后重新计算L4信号'
        },
        'l2_internal': {
            title: '风险优先原则',
            type: 'warning',
            description: 'L2内部冲突时，止损阀（基本面止损阀/流动性减仓阀）优先于止盈阀'
        }
    };
    simulation.value.result = scenarios[simulation.value.scenario];
};
onMounted(() => {
    console.log('信号等级与冲突处理页面已加载');
});
debugger; /* PartiallyEnd: #3632/scriptSetup.vue */
const __VLS_ctx = {};
let __VLS_components;
let __VLS_directives;
/** @type {__VLS_StyleScopedClasses['conflict-rules']} */ ;
/** @type {__VLS_StyleScopedClasses['conflict-rules']} */ ;
/** @type {__VLS_StyleScopedClasses['rule-content']} */ ;
// CSS variable injection 
// CSS variable injection end 
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "signal-priority-container" },
});
const __VLS_0 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_1 = __VLS_asFunctionalComponent(__VLS_0, new __VLS_0({
    header: "信号等级与冲突处理法典",
    ...{ class: "signal-card" },
}));
const __VLS_2 = __VLS_1({
    header: "信号等级与冲突处理法典",
    ...{ class: "signal-card" },
}, ...__VLS_functionalComponentArgsRest(__VLS_1));
__VLS_3.slots.default;
const __VLS_4 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_5 = __VLS_asFunctionalComponent(__VLS_4, new __VLS_4({
    header: "信号等级定义",
    ...{ class: "signal-levels" },
}));
const __VLS_6 = __VLS_5({
    header: "信号等级定义",
    ...{ class: "signal-levels" },
}, ...__VLS_functionalComponentArgsRest(__VLS_5));
__VLS_7.slots.default;
const __VLS_8 = {}.ElTable;
/** @type {[typeof __VLS_components.ElTable, typeof __VLS_components.elTable, typeof __VLS_components.ElTable, typeof __VLS_components.elTable, ]} */ ;
// @ts-ignore
const __VLS_9 = __VLS_asFunctionalComponent(__VLS_8, new __VLS_8({
    data: (__VLS_ctx.signalLevels),
    ...{ style: {} },
    stripe: true,
}));
const __VLS_10 = __VLS_9({
    data: (__VLS_ctx.signalLevels),
    ...{ style: {} },
    stripe: true,
}, ...__VLS_functionalComponentArgsRest(__VLS_9));
__VLS_11.slots.default;
const __VLS_12 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_13 = __VLS_asFunctionalComponent(__VLS_12, new __VLS_12({
    prop: "level",
    label: "等级",
    width: "80",
    align: "center",
}));
const __VLS_14 = __VLS_13({
    prop: "level",
    label: "等级",
    width: "80",
    align: "center",
}, ...__VLS_functionalComponentArgsRest(__VLS_13));
__VLS_15.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_15.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_16 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_17 = __VLS_asFunctionalComponent(__VLS_16, new __VLS_16({
        type: (__VLS_ctx.getLevelTagType(row.level)),
        size: "large",
    }));
    const __VLS_18 = __VLS_17({
        type: (__VLS_ctx.getLevelTagType(row.level)),
        size: "large",
    }, ...__VLS_functionalComponentArgsRest(__VLS_17));
    __VLS_19.slots.default;
    (row.level);
    var __VLS_19;
}
var __VLS_15;
const __VLS_20 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_21 = __VLS_asFunctionalComponent(__VLS_20, new __VLS_20({
    prop: "name",
    label: "信号名称",
    width: "180",
}));
const __VLS_22 = __VLS_21({
    prop: "name",
    label: "信号名称",
    width: "180",
}, ...__VLS_functionalComponentArgsRest(__VLS_21));
const __VLS_24 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_25 = __VLS_asFunctionalComponent(__VLS_24, new __VLS_24({
    prop: "trigger",
    label: "触发来源",
}));
const __VLS_26 = __VLS_25({
    prop: "trigger",
    label: "触发来源",
}, ...__VLS_functionalComponentArgsRest(__VLS_25));
const __VLS_28 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_29 = __VLS_asFunctionalComponent(__VLS_28, new __VLS_28({
    prop: "priority",
    label: "优先级",
    width: "100",
    align: "center",
}));
const __VLS_30 = __VLS_29({
    prop: "priority",
    label: "优先级",
    width: "100",
    align: "center",
}, ...__VLS_functionalComponentArgsRest(__VLS_29));
__VLS_31.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_31.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_32 = {}.ElRate;
    /** @type {[typeof __VLS_components.ElRate, typeof __VLS_components.elRate, ]} */ ;
    // @ts-ignore
    const __VLS_33 = __VLS_asFunctionalComponent(__VLS_32, new __VLS_32({
        modelValue: (row.priorityValue),
        max: (5),
        disabled: true,
        showScore: true,
        textColor: "#ff9900",
        scoreTemplate: "{value}",
    }));
    const __VLS_34 = __VLS_33({
        modelValue: (row.priorityValue),
        max: (5),
        disabled: true,
        showScore: true,
        textColor: "#ff9900",
        scoreTemplate: "{value}",
    }, ...__VLS_functionalComponentArgsRest(__VLS_33));
}
var __VLS_31;
const __VLS_36 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_37 = __VLS_asFunctionalComponent(__VLS_36, new __VLS_36({
    prop: "action",
    label: "规定动作",
}));
const __VLS_38 = __VLS_37({
    prop: "action",
    label: "规定动作",
}, ...__VLS_functionalComponentArgsRest(__VLS_37));
var __VLS_11;
var __VLS_7;
const __VLS_40 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_41 = __VLS_asFunctionalComponent(__VLS_40, new __VLS_40({
    header: "当前活跃信号",
    ...{ class: "active-signals" },
    ...{ style: {} },
}));
const __VLS_42 = __VLS_41({
    header: "当前活跃信号",
    ...{ class: "active-signals" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_41));
__VLS_43.slots.default;
if (__VLS_ctx.hasActiveSignals) {
    const __VLS_44 = {}.ElAlert;
    /** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
    // @ts-ignore
    const __VLS_45 = __VLS_asFunctionalComponent(__VLS_44, new __VLS_44({
        title: (`检测到 ${__VLS_ctx.activeSignalsCount} 个活跃信号`),
        type: (__VLS_ctx.getHighestSignalAlertType()),
        description: (`最高优先级信号：${__VLS_ctx.highestPrioritySignal.name}（${__VLS_ctx.highestPrioritySignal.level}）`),
        showIcon: true,
        closable: (false),
    }));
    const __VLS_46 = __VLS_45({
        title: (`检测到 ${__VLS_ctx.activeSignalsCount} 个活跃信号`),
        type: (__VLS_ctx.getHighestSignalAlertType()),
        description: (`最高优先级信号：${__VLS_ctx.highestPrioritySignal.name}（${__VLS_ctx.highestPrioritySignal.level}）`),
        showIcon: true,
        closable: (false),
    }, ...__VLS_functionalComponentArgsRest(__VLS_45));
}
if (__VLS_ctx.hasActiveSignals) {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "signal-conflict-resolution" },
    });
    const __VLS_48 = {}.ElDivider;
    /** @type {[typeof __VLS_components.ElDivider, typeof __VLS_components.elDivider, ]} */ ;
    // @ts-ignore
    const __VLS_49 = __VLS_asFunctionalComponent(__VLS_48, new __VLS_48({}));
    const __VLS_50 = __VLS_49({}, ...__VLS_functionalComponentArgsRest(__VLS_49));
    __VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
    const __VLS_52 = {}.ElCard;
    /** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
    // @ts-ignore
    const __VLS_53 = __VLS_asFunctionalComponent(__VLS_52, new __VLS_52({
        shadow: "hover",
        ...{ style: {} },
    }));
    const __VLS_54 = __VLS_53({
        shadow: "hover",
        ...{ style: {} },
    }, ...__VLS_functionalComponentArgsRest(__VLS_53));
    __VLS_55.slots.default;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "resolution-result" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "final-signal" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.h5, __VLS_intrinsicElements.h5)({});
    const __VLS_56 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_57 = __VLS_asFunctionalComponent(__VLS_56, new __VLS_56({
        type: (__VLS_ctx.getLevelTagType(__VLS_ctx.finalSignal.level)),
        size: "large",
    }));
    const __VLS_58 = __VLS_57({
        type: (__VLS_ctx.getLevelTagType(__VLS_ctx.finalSignal.level)),
        size: "large",
    }, ...__VLS_functionalComponentArgsRest(__VLS_57));
    __VLS_59.slots.default;
    (__VLS_ctx.finalSignal.level);
    (__VLS_ctx.finalSignal.name);
    var __VLS_59;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({
        ...{ class: "signal-description" },
    });
    (__VLS_ctx.finalSignal.description);
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "conflict-rules" },
        ...{ style: {} },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.h5, __VLS_intrinsicElements.h5)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.ul, __VLS_intrinsicElements.ul)({});
    for (const [rule] of __VLS_getVForSourceType((__VLS_ctx.appliedRules))) {
        __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({
            key: (rule),
        });
        (rule);
    }
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "execution-actions" },
        ...{ style: {} },
    });
    const __VLS_60 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_61 = __VLS_asFunctionalComponent(__VLS_60, new __VLS_60({
        ...{ 'onClick': {} },
        type: "primary",
        size: "large",
    }));
    const __VLS_62 = __VLS_61({
        ...{ 'onClick': {} },
        type: "primary",
        size: "large",
    }, ...__VLS_functionalComponentArgsRest(__VLS_61));
    let __VLS_64;
    let __VLS_65;
    let __VLS_66;
    const __VLS_67 = {
        onClick: (__VLS_ctx.executeFinalSignal)
    };
    __VLS_63.slots.default;
    const __VLS_68 = {}.ElIcon;
    /** @type {[typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, ]} */ ;
    // @ts-ignore
    const __VLS_69 = __VLS_asFunctionalComponent(__VLS_68, new __VLS_68({}));
    const __VLS_70 = __VLS_69({}, ...__VLS_functionalComponentArgsRest(__VLS_69));
    __VLS_71.slots.default;
    const __VLS_72 = {}.Check;
    /** @type {[typeof __VLS_components.Check, ]} */ ;
    // @ts-ignore
    const __VLS_73 = __VLS_asFunctionalComponent(__VLS_72, new __VLS_72({}));
    const __VLS_74 = __VLS_73({}, ...__VLS_functionalComponentArgsRest(__VLS_73));
    var __VLS_71;
    var __VLS_63;
    const __VLS_76 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_77 = __VLS_asFunctionalComponent(__VLS_76, new __VLS_76({
        ...{ 'onClick': {} },
        type: "warning",
        size: "large",
    }));
    const __VLS_78 = __VLS_77({
        ...{ 'onClick': {} },
        type: "warning",
        size: "large",
    }, ...__VLS_functionalComponentArgsRest(__VLS_77));
    let __VLS_80;
    let __VLS_81;
    let __VLS_82;
    const __VLS_83 = {
        onClick: (__VLS_ctx.reviewConflictDetails)
    };
    __VLS_79.slots.default;
    const __VLS_84 = {}.ElIcon;
    /** @type {[typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, ]} */ ;
    // @ts-ignore
    const __VLS_85 = __VLS_asFunctionalComponent(__VLS_84, new __VLS_84({}));
    const __VLS_86 = __VLS_85({}, ...__VLS_functionalComponentArgsRest(__VLS_85));
    __VLS_87.slots.default;
    const __VLS_88 = {}.View;
    /** @type {[typeof __VLS_components.View, ]} */ ;
    // @ts-ignore
    const __VLS_89 = __VLS_asFunctionalComponent(__VLS_88, new __VLS_88({}));
    const __VLS_90 = __VLS_89({}, ...__VLS_functionalComponentArgsRest(__VLS_89));
    var __VLS_87;
    var __VLS_79;
    var __VLS_55;
}
else {
    const __VLS_92 = {}.ElResult;
    /** @type {[typeof __VLS_components.ElResult, typeof __VLS_components.elResult, typeof __VLS_components.ElResult, typeof __VLS_components.elResult, ]} */ ;
    // @ts-ignore
    const __VLS_93 = __VLS_asFunctionalComponent(__VLS_92, new __VLS_92({
        icon: "success",
        title: "无活跃信号冲突",
        subTitle: "系统运行正常，所有信号按优先级顺序执行",
    }));
    const __VLS_94 = __VLS_93({
        icon: "success",
        title: "无活跃信号冲突",
        subTitle: "系统运行正常，所有信号按优先级顺序执行",
    }, ...__VLS_functionalComponentArgsRest(__VLS_93));
    __VLS_95.slots.default;
    {
        const { extra: __VLS_thisSlot } = __VLS_95.slots;
        const __VLS_96 = {}.ElButton;
        /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
        // @ts-ignore
        const __VLS_97 = __VLS_asFunctionalComponent(__VLS_96, new __VLS_96({
            ...{ 'onClick': {} },
            type: "primary",
        }));
        const __VLS_98 = __VLS_97({
            ...{ 'onClick': {} },
            type: "primary",
        }, ...__VLS_functionalComponentArgsRest(__VLS_97));
        let __VLS_100;
        let __VLS_101;
        let __VLS_102;
        const __VLS_103 = {
            onClick: (__VLS_ctx.refreshSignalStatus)
        };
        __VLS_99.slots.default;
        var __VLS_99;
    }
    var __VLS_95;
}
var __VLS_43;
const __VLS_104 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_105 = __VLS_asFunctionalComponent(__VLS_104, new __VLS_104({
    header: "冲突处理规则",
    ...{ class: "conflict-rules" },
    ...{ style: {} },
}));
const __VLS_106 = __VLS_105({
    header: "冲突处理规则",
    ...{ class: "conflict-rules" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_105));
__VLS_107.slots.default;
const __VLS_108 = {}.ElCollapse;
/** @type {[typeof __VLS_components.ElCollapse, typeof __VLS_components.elCollapse, typeof __VLS_components.ElCollapse, typeof __VLS_components.elCollapse, ]} */ ;
// @ts-ignore
const __VLS_109 = __VLS_asFunctionalComponent(__VLS_108, new __VLS_108({
    modelValue: (__VLS_ctx.activeRules),
}));
const __VLS_110 = __VLS_109({
    modelValue: (__VLS_ctx.activeRules),
}, ...__VLS_functionalComponentArgsRest(__VLS_109));
__VLS_111.slots.default;
const __VLS_112 = {}.ElCollapseItem;
/** @type {[typeof __VLS_components.ElCollapseItem, typeof __VLS_components.elCollapseItem, typeof __VLS_components.ElCollapseItem, typeof __VLS_components.elCollapseItem, ]} */ ;
// @ts-ignore
const __VLS_113 = __VLS_asFunctionalComponent(__VLS_112, new __VLS_112({
    title: "1. 高等级优先原则",
    name: "1",
}));
const __VLS_114 = __VLS_113({
    title: "1. 高等级优先原则",
    name: "1",
}, ...__VLS_functionalComponentArgsRest(__VLS_113));
__VLS_115.slots.default;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "rule-content" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
const __VLS_116 = {}.ElAlert;
/** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
// @ts-ignore
const __VLS_117 = __VLS_asFunctionalComponent(__VLS_116, new __VLS_116({
    title: "示例：L1 vs 任何其他信号 → 执行L1",
    type: "warning",
    closable: (false),
    ...{ style: {} },
}));
const __VLS_118 = __VLS_117({
    title: "示例：L1 vs 任何其他信号 → 执行L1",
    type: "warning",
    closable: (false),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_117));
var __VLS_115;
const __VLS_120 = {}.ElCollapseItem;
/** @type {[typeof __VLS_components.ElCollapseItem, typeof __VLS_components.elCollapseItem, typeof __VLS_components.ElCollapseItem, typeof __VLS_components.elCollapseItem, ]} */ ;
// @ts-ignore
const __VLS_121 = __VLS_asFunctionalComponent(__VLS_120, new __VLS_120({
    title: "2. 风险优先原则",
    name: "2",
}));
const __VLS_122 = __VLS_121({
    title: "2. 风险优先原则",
    name: "2",
}, ...__VLS_functionalComponentArgsRest(__VLS_121));
__VLS_123.slots.default;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "rule-content" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
const __VLS_124 = {}.ElAlert;
/** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
// @ts-ignore
const __VLS_125 = __VLS_asFunctionalComponent(__VLS_124, new __VLS_124({
    title: "示例：L2内部冲突 → 基本面止损阀/流动性减仓阀 > 泡沫止盈阀",
    type: "warning",
    closable: (false),
    ...{ style: {} },
}));
const __VLS_126 = __VLS_125({
    title: "示例：L2内部冲突 → 基本面止损阀/流动性减仓阀 > 泡沫止盈阀",
    type: "warning",
    closable: (false),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_125));
var __VLS_123;
const __VLS_128 = {}.ElCollapseItem;
/** @type {[typeof __VLS_components.ElCollapseItem, typeof __VLS_components.elCollapseItem, typeof __VLS_components.ElCollapseItem, typeof __VLS_components.elCollapseItem, ]} */ ;
// @ts-ignore
const __VLS_129 = __VLS_asFunctionalComponent(__VLS_128, new __VLS_128({
    title: "3. 数据刷新原则",
    name: "3",
}));
const __VLS_130 = __VLS_129({
    title: "3. 数据刷新原则",
    name: "3",
}, ...__VLS_functionalComponentArgsRest(__VLS_129));
__VLS_131.slots.default;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "rule-content" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
const __VLS_132 = {}.ElAlert;
/** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
// @ts-ignore
const __VLS_133 = __VLS_asFunctionalComponent(__VLS_132, new __VLS_132({
    title: "示例：L2执行后 → 重新计算权重 → 生成新的L3/L4信号",
    type: "info",
    closable: (false),
    ...{ style: {} },
}));
const __VLS_134 = __VLS_133({
    title: "示例：L2执行后 → 重新计算权重 → 生成新的L3/L4信号",
    type: "info",
    closable: (false),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_133));
var __VLS_131;
var __VLS_111;
var __VLS_107;
const __VLS_136 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_137 = __VLS_asFunctionalComponent(__VLS_136, new __VLS_136({
    header: "冲突场景模拟",
    ...{ class: "conflict-simulation" },
    ...{ style: {} },
}));
const __VLS_138 = __VLS_137({
    header: "冲突场景模拟",
    ...{ class: "conflict-simulation" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_137));
__VLS_139.slots.default;
const __VLS_140 = {}.ElForm;
/** @type {[typeof __VLS_components.ElForm, typeof __VLS_components.elForm, typeof __VLS_components.ElForm, typeof __VLS_components.elForm, ]} */ ;
// @ts-ignore
const __VLS_141 = __VLS_asFunctionalComponent(__VLS_140, new __VLS_140({
    model: (__VLS_ctx.simulation),
    labelWidth: "120px",
}));
const __VLS_142 = __VLS_141({
    model: (__VLS_ctx.simulation),
    labelWidth: "120px",
}, ...__VLS_functionalComponentArgsRest(__VLS_141));
__VLS_143.slots.default;
const __VLS_144 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_145 = __VLS_asFunctionalComponent(__VLS_144, new __VLS_144({
    label: "模拟场景",
}));
const __VLS_146 = __VLS_145({
    label: "模拟场景",
}, ...__VLS_functionalComponentArgsRest(__VLS_145));
__VLS_147.slots.default;
const __VLS_148 = {}.ElSelect;
/** @type {[typeof __VLS_components.ElSelect, typeof __VLS_components.elSelect, typeof __VLS_components.ElSelect, typeof __VLS_components.elSelect, ]} */ ;
// @ts-ignore
const __VLS_149 = __VLS_asFunctionalComponent(__VLS_148, new __VLS_148({
    modelValue: (__VLS_ctx.simulation.scenario),
    placeholder: "选择冲突场景",
}));
const __VLS_150 = __VLS_149({
    modelValue: (__VLS_ctx.simulation.scenario),
    placeholder: "选择冲突场景",
}, ...__VLS_functionalComponentArgsRest(__VLS_149));
__VLS_151.slots.default;
const __VLS_152 = {}.ElOption;
/** @type {[typeof __VLS_components.ElOption, typeof __VLS_components.elOption, ]} */ ;
// @ts-ignore
const __VLS_153 = __VLS_asFunctionalComponent(__VLS_152, new __VLS_152({
    label: "L1 vs L2 - 紧急动用本金 vs 安全阀",
    value: "l1_vs_l2",
}));
const __VLS_154 = __VLS_153({
    label: "L1 vs L2 - 紧急动用本金 vs 安全阀",
    value: "l1_vs_l2",
}, ...__VLS_functionalComponentArgsRest(__VLS_153));
const __VLS_156 = {}.ElOption;
/** @type {[typeof __VLS_components.ElOption, typeof __VLS_components.elOption, ]} */ ;
// @ts-ignore
const __VLS_157 = __VLS_asFunctionalComponent(__VLS_156, new __VLS_156({
    label: "L2 vs L3 - 安全阀 vs 阈值再平衡",
    value: "l2_vs_l3",
}));
const __VLS_158 = __VLS_157({
    label: "L2 vs L3 - 安全阀 vs 阈值再平衡",
    value: "l2_vs_l3",
}, ...__VLS_functionalComponentArgsRest(__VLS_157));
const __VLS_160 = {}.ElOption;
/** @type {[typeof __VLS_components.ElOption, typeof __VLS_components.elOption, ]} */ ;
// @ts-ignore
const __VLS_161 = __VLS_asFunctionalComponent(__VLS_160, new __VLS_160({
    label: "L3 vs L4 - 阈值再平衡 vs 定时再平衡",
    value: "l3_vs_l4",
}));
const __VLS_162 = __VLS_161({
    label: "L3 vs L4 - 阈值再平衡 vs 定时再平衡",
    value: "l3_vs_l4",
}, ...__VLS_functionalComponentArgsRest(__VLS_161));
const __VLS_164 = {}.ElOption;
/** @type {[typeof __VLS_components.ElOption, typeof __VLS_components.elOption, ]} */ ;
// @ts-ignore
const __VLS_165 = __VLS_asFunctionalComponent(__VLS_164, new __VLS_164({
    label: "L2内部冲突 - 止盈阀 vs 止损阀",
    value: "l2_internal",
}));
const __VLS_166 = __VLS_165({
    label: "L2内部冲突 - 止盈阀 vs 止损阀",
    value: "l2_internal",
}, ...__VLS_functionalComponentArgsRest(__VLS_165));
var __VLS_151;
var __VLS_147;
const __VLS_168 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_169 = __VLS_asFunctionalComponent(__VLS_168, new __VLS_168({}));
const __VLS_170 = __VLS_169({}, ...__VLS_functionalComponentArgsRest(__VLS_169));
__VLS_171.slots.default;
const __VLS_172 = {}.ElButton;
/** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
// @ts-ignore
const __VLS_173 = __VLS_asFunctionalComponent(__VLS_172, new __VLS_172({
    ...{ 'onClick': {} },
    type: "primary",
}));
const __VLS_174 = __VLS_173({
    ...{ 'onClick': {} },
    type: "primary",
}, ...__VLS_functionalComponentArgsRest(__VLS_173));
let __VLS_176;
let __VLS_177;
let __VLS_178;
const __VLS_179 = {
    onClick: (__VLS_ctx.runSimulation)
};
__VLS_175.slots.default;
var __VLS_175;
var __VLS_171;
var __VLS_143;
if (__VLS_ctx.simulation.result) {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "simulation-result" },
        ...{ style: {} },
    });
    const __VLS_180 = {}.ElAlert;
    /** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
    // @ts-ignore
    const __VLS_181 = __VLS_asFunctionalComponent(__VLS_180, new __VLS_180({
        title: (__VLS_ctx.simulation.result.title),
        type: (__VLS_ctx.simulation.result.type),
        description: (__VLS_ctx.simulation.result.description),
        showIcon: true,
    }));
    const __VLS_182 = __VLS_181({
        title: (__VLS_ctx.simulation.result.title),
        type: (__VLS_ctx.simulation.result.type),
        description: (__VLS_ctx.simulation.result.description),
        showIcon: true,
    }, ...__VLS_functionalComponentArgsRest(__VLS_181));
}
var __VLS_139;
var __VLS_3;
/** @type {__VLS_StyleScopedClasses['signal-priority-container']} */ ;
/** @type {__VLS_StyleScopedClasses['signal-card']} */ ;
/** @type {__VLS_StyleScopedClasses['signal-levels']} */ ;
/** @type {__VLS_StyleScopedClasses['active-signals']} */ ;
/** @type {__VLS_StyleScopedClasses['signal-conflict-resolution']} */ ;
/** @type {__VLS_StyleScopedClasses['resolution-result']} */ ;
/** @type {__VLS_StyleScopedClasses['final-signal']} */ ;
/** @type {__VLS_StyleScopedClasses['signal-description']} */ ;
/** @type {__VLS_StyleScopedClasses['conflict-rules']} */ ;
/** @type {__VLS_StyleScopedClasses['execution-actions']} */ ;
/** @type {__VLS_StyleScopedClasses['conflict-rules']} */ ;
/** @type {__VLS_StyleScopedClasses['rule-content']} */ ;
/** @type {__VLS_StyleScopedClasses['rule-content']} */ ;
/** @type {__VLS_StyleScopedClasses['rule-content']} */ ;
/** @type {__VLS_StyleScopedClasses['conflict-simulation']} */ ;
/** @type {__VLS_StyleScopedClasses['simulation-result']} */ ;
var __VLS_dollars;
const __VLS_self = (await import('vue')).defineComponent({
    setup() {
        return {
            signalLevels: signalLevels,
            finalSignal: finalSignal,
            appliedRules: appliedRules,
            simulation: simulation,
            activeRules: activeRules,
            hasActiveSignals: hasActiveSignals,
            activeSignalsCount: activeSignalsCount,
            highestPrioritySignal: highestPrioritySignal,
            getLevelTagType: getLevelTagType,
            getHighestSignalAlertType: getHighestSignalAlertType,
            executeFinalSignal: executeFinalSignal,
            reviewConflictDetails: reviewConflictDetails,
            refreshSignalStatus: refreshSignalStatus,
            runSimulation: runSimulation,
        };
    },
});
export default (await import('vue')).defineComponent({
    setup() {
        return {};
    },
});
; /* PartiallyEnd: #4569/main.vue */
