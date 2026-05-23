import { ref, onMounted } from 'vue';
import { ElMessage, ElMessageBox } from 'element-plus';
// 信号等级与冲突处理相关数据
const activeSignalTab = ref('levels');
// 当前操作清单
const currentOperation = ref({
    id: 'OP20240115001',
    type: '阈值再平衡',
    title: '资产权重突破容忍区间',
    description: '检测到510330.XSHG权重突破容忍区间，建议立即执行阈值再平衡操作',
    triggerTime: '2024-01-15 15:30:00',
    actions: [
        { etfCode: '510330.XSHG', action: '卖出', amount: 12500, referencePrice: 3.85 },
        { etfCode: '159915.XSHE', action: '买入', amount: 8500, referencePrice: 2.12 },
        { etfCode: '513100.XSHG', action: '买入', amount: 4000, referencePrice: 1.45 }
    ]
});
// 执行反馈记录
const feedbackRecords = ref([
    {
        date: '2024-01-10',
        type: '季度定投',
        status: '已完成',
        actions: '买入510330(2500元), 159915(1500元), 510500(1500元), 513100(1000元), 159920(1000元)',
        feedback: '全部成交，执行顺利'
    },
    {
        date: '2024-01-05',
        type: '阈值再平衡',
        status: '部分完成',
        actions: '卖出513100(8000元), 买入510330(6000元)',
        feedback: '513100因涨跌停未成交，已连续挂单3日'
    },
    {
        date: '2023-12-30',
        type: '年度再平衡',
        status: '已完成',
        actions: '全面调整至目标权重，合并第一季度定投',
        feedback: '执行完成，组合已复位至目标配置'
    }
]);
// 手动反馈
const manualFeedback = ref({
    type: '',
    date: '',
    actions: '',
    feedback: ''
});
// 方法
const getOperationAlertType = (type) => {
    const typeMap = {
        '阈值再平衡': 'danger',
        '季度定投': 'warning',
        '年度再平衡': 'info',
        '风控操作': 'danger'
    };
    return typeMap[type] || 'info';
};
const startExecution = async () => {
    try {
        await ElMessageBox.confirm('确认开始执行当前操作清单？请确保已复核操作逻辑。', '确认执行', {
            confirmButtonText: '确认执行',
            cancelButtonText: '取消',
            type: 'warning'
        });
        ElMessage.success('操作执行已开始，请在交易时段完成交易');
        // 模拟执行过程
        setTimeout(() => {
            feedbackRecords.value.unshift({
                date: new Date().toISOString().split('T')[0],
                type: currentOperation.value.type,
                status: '执行中',
                actions: currentOperation.value.actions.map(a => `${a.etfCode}${a.action}${a.amount}元`).join(', '),
                feedback: '正在执行中...'
            });
        }, 1000);
    }
    catch (error) {
        ElMessage.info('操作已取消');
    }
};
const reviewOperation = () => {
    ElMessageBox.alert(`操作触发逻辑：${currentOperation.value.description}\n\n` +
        '请复核：\n' +
        '1. 权重偏离是否确实突破容忍区间\n' +
        '2. 操作金额计算是否正确\n' +
        '3. 参考价格是否合理', '操作复核');
};
const refreshOperations = () => {
    ElMessage.info('已刷新操作状态');
};
const viewFeedbackDetail = (row) => {
    ElMessageBox.alert(`执行详情：\n` +
        `日期：${row.date}\n` +
        `类型：${row.type}\n` +
        `状态：${row.status}\n` +
        `操作：${row.actions}\n` +
        `反馈：${row.feedback}`, '执行反馈详情');
};
const submitManualFeedback = () => {
    if (!manualFeedback.value.type || !manualFeedback.value.date ||
        !manualFeedback.value.actions) {
        ElMessage.warning('请填写完整的反馈信息');
        return;
    }
    const typeMap = {
        'threshold': '阈值再平衡',
        'quarterly': '季度定投',
        'annual': '年度再平衡',
        'risk': '风控操作'
    };
    feedbackRecords.value.unshift({
        date: manualFeedback.value.date,
        type: typeMap[manualFeedback.value.type] || manualFeedback.value.type,
        status: '已完成',
        actions: manualFeedback.value.actions,
        feedback: manualFeedback.value.feedback || '手动记录'
    });
    ElMessage.success('反馈记录已提交');
    manualFeedback.value = { type: '', date: '', actions: '', feedback: '' };
};
onMounted(() => {
    console.log('操作执行与反馈页面已加载');
});
debugger; /* PartiallyEnd: #3632/scriptSetup.vue */
const __VLS_ctx = {};
let __VLS_components;
let __VLS_directives;
/** @type {__VLS_StyleScopedClasses['execution-window']} */ ;
/** @type {__VLS_StyleScopedClasses['execution-window']} */ ;
// CSS variable injection 
// CSS variable injection end 
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "operation-container" },
});
const __VLS_0 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_1 = __VLS_asFunctionalComponent(__VLS_0, new __VLS_0({
    header: "操作执行与反馈",
    ...{ class: "operation-card" },
}));
const __VLS_2 = __VLS_1({
    header: "操作执行与反馈",
    ...{ class: "operation-card" },
}, ...__VLS_functionalComponentArgsRest(__VLS_1));
__VLS_3.slots.default;
if (__VLS_ctx.currentOperation) {
    const __VLS_4 = {}.ElCard;
    /** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
    // @ts-ignore
    const __VLS_5 = __VLS_asFunctionalComponent(__VLS_4, new __VLS_4({
        header: "当前操作清单",
        ...{ class: "current-operation" },
    }));
    const __VLS_6 = __VLS_5({
        header: "当前操作清单",
        ...{ class: "current-operation" },
    }, ...__VLS_functionalComponentArgsRest(__VLS_5));
    __VLS_7.slots.default;
    const __VLS_8 = {}.ElAlert;
    /** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
    // @ts-ignore
    const __VLS_9 = __VLS_asFunctionalComponent(__VLS_8, new __VLS_8({
        title: (`${__VLS_ctx.currentOperation.type} - ${__VLS_ctx.currentOperation.title}`),
        type: (__VLS_ctx.getOperationAlertType(__VLS_ctx.currentOperation.type) === 'danger' ? 'error' : __VLS_ctx.getOperationAlertType(__VLS_ctx.currentOperation.type)),
        description: (__VLS_ctx.currentOperation.description),
        showIcon: true,
        closable: (false),
    }));
    const __VLS_10 = __VLS_9({
        title: (`${__VLS_ctx.currentOperation.type} - ${__VLS_ctx.currentOperation.title}`),
        type: (__VLS_ctx.getOperationAlertType(__VLS_ctx.currentOperation.type) === 'danger' ? 'error' : __VLS_ctx.getOperationAlertType(__VLS_ctx.currentOperation.type)),
        description: (__VLS_ctx.currentOperation.description),
        showIcon: true,
        closable: (false),
    }, ...__VLS_functionalComponentArgsRest(__VLS_9));
    const __VLS_12 = {}.ElDivider;
    /** @type {[typeof __VLS_components.ElDivider, typeof __VLS_components.elDivider, ]} */ ;
    // @ts-ignore
    const __VLS_13 = __VLS_asFunctionalComponent(__VLS_12, new __VLS_12({}));
    const __VLS_14 = __VLS_13({}, ...__VLS_functionalComponentArgsRest(__VLS_13));
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "operation-details" },
    });
    const __VLS_16 = {}.ElRow;
    /** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
    // @ts-ignore
    const __VLS_17 = __VLS_asFunctionalComponent(__VLS_16, new __VLS_16({
        gutter: (20),
    }));
    const __VLS_18 = __VLS_17({
        gutter: (20),
    }, ...__VLS_functionalComponentArgsRest(__VLS_17));
    __VLS_19.slots.default;
    const __VLS_20 = {}.ElCol;
    /** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
    // @ts-ignore
    const __VLS_21 = __VLS_asFunctionalComponent(__VLS_20, new __VLS_20({
        span: (12),
    }));
    const __VLS_22 = __VLS_21({
        span: (12),
    }, ...__VLS_functionalComponentArgsRest(__VLS_21));
    __VLS_23.slots.default;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
    const __VLS_24 = {}.ElTable;
    /** @type {[typeof __VLS_components.ElTable, typeof __VLS_components.elTable, typeof __VLS_components.ElTable, typeof __VLS_components.elTable, ]} */ ;
    // @ts-ignore
    const __VLS_25 = __VLS_asFunctionalComponent(__VLS_24, new __VLS_24({
        data: (__VLS_ctx.currentOperation.actions),
        size: "small",
        ...{ style: {} },
    }));
    const __VLS_26 = __VLS_25({
        data: (__VLS_ctx.currentOperation.actions),
        size: "small",
        ...{ style: {} },
    }, ...__VLS_functionalComponentArgsRest(__VLS_25));
    __VLS_27.slots.default;
    const __VLS_28 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_29 = __VLS_asFunctionalComponent(__VLS_28, new __VLS_28({
        prop: "etfCode",
        label: "ETF代码",
        width: "100",
    }));
    const __VLS_30 = __VLS_29({
        prop: "etfCode",
        label: "ETF代码",
        width: "100",
    }, ...__VLS_functionalComponentArgsRest(__VLS_29));
    const __VLS_32 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_33 = __VLS_asFunctionalComponent(__VLS_32, new __VLS_32({
        prop: "action",
        label: "操作",
        width: "80",
    }));
    const __VLS_34 = __VLS_33({
        prop: "action",
        label: "操作",
        width: "80",
    }, ...__VLS_functionalComponentArgsRest(__VLS_33));
    __VLS_35.slots.default;
    {
        const { default: __VLS_thisSlot } = __VLS_35.slots;
        const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
        const __VLS_36 = {}.ElTag;
        /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
        // @ts-ignore
        const __VLS_37 = __VLS_asFunctionalComponent(__VLS_36, new __VLS_36({
            type: (row.action === '买入' ? 'success' : 'danger'),
            size: "small",
        }));
        const __VLS_38 = __VLS_37({
            type: (row.action === '买入' ? 'success' : 'danger'),
            size: "small",
        }, ...__VLS_functionalComponentArgsRest(__VLS_37));
        __VLS_39.slots.default;
        (row.action);
        var __VLS_39;
    }
    var __VLS_35;
    const __VLS_40 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_41 = __VLS_asFunctionalComponent(__VLS_40, new __VLS_40({
        prop: "amount",
        label: "金额(元)",
    }));
    const __VLS_42 = __VLS_41({
        prop: "amount",
        label: "金额(元)",
    }, ...__VLS_functionalComponentArgsRest(__VLS_41));
    const __VLS_44 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_45 = __VLS_asFunctionalComponent(__VLS_44, new __VLS_44({
        prop: "referencePrice",
        label: "参考价",
    }));
    const __VLS_46 = __VLS_45({
        prop: "referencePrice",
        label: "参考价",
    }, ...__VLS_functionalComponentArgsRest(__VLS_45));
    var __VLS_27;
    var __VLS_23;
    const __VLS_48 = {}.ElCol;
    /** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
    // @ts-ignore
    const __VLS_49 = __VLS_asFunctionalComponent(__VLS_48, new __VLS_48({
        span: (12),
    }));
    const __VLS_50 = __VLS_49({
        span: (12),
    }, ...__VLS_functionalComponentArgsRest(__VLS_49));
    __VLS_51.slots.default;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "execution-window" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.ul, __VLS_intrinsicElements.ul)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "action-buttons" },
        ...{ style: {} },
    });
    const __VLS_52 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_53 = __VLS_asFunctionalComponent(__VLS_52, new __VLS_52({
        ...{ 'onClick': {} },
        type: "primary",
        size: "large",
    }));
    const __VLS_54 = __VLS_53({
        ...{ 'onClick': {} },
        type: "primary",
        size: "large",
    }, ...__VLS_functionalComponentArgsRest(__VLS_53));
    let __VLS_56;
    let __VLS_57;
    let __VLS_58;
    const __VLS_59 = {
        onClick: (__VLS_ctx.startExecution)
    };
    __VLS_55.slots.default;
    const __VLS_60 = {}.ElIcon;
    /** @type {[typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, ]} */ ;
    // @ts-ignore
    const __VLS_61 = __VLS_asFunctionalComponent(__VLS_60, new __VLS_60({}));
    const __VLS_62 = __VLS_61({}, ...__VLS_functionalComponentArgsRest(__VLS_61));
    __VLS_63.slots.default;
    const __VLS_64 = {}.Check;
    /** @type {[typeof __VLS_components.Check, ]} */ ;
    // @ts-ignore
    const __VLS_65 = __VLS_asFunctionalComponent(__VLS_64, new __VLS_64({}));
    const __VLS_66 = __VLS_65({}, ...__VLS_functionalComponentArgsRest(__VLS_65));
    var __VLS_63;
    var __VLS_55;
    const __VLS_68 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_69 = __VLS_asFunctionalComponent(__VLS_68, new __VLS_68({
        ...{ 'onClick': {} },
        type: "warning",
        size: "large",
    }));
    const __VLS_70 = __VLS_69({
        ...{ 'onClick': {} },
        type: "warning",
        size: "large",
    }, ...__VLS_functionalComponentArgsRest(__VLS_69));
    let __VLS_72;
    let __VLS_73;
    let __VLS_74;
    const __VLS_75 = {
        onClick: (__VLS_ctx.reviewOperation)
    };
    __VLS_71.slots.default;
    const __VLS_76 = {}.ElIcon;
    /** @type {[typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, typeof __VLS_components.ElIcon, typeof __VLS_components.elIcon, ]} */ ;
    // @ts-ignore
    const __VLS_77 = __VLS_asFunctionalComponent(__VLS_76, new __VLS_76({}));
    const __VLS_78 = __VLS_77({}, ...__VLS_functionalComponentArgsRest(__VLS_77));
    __VLS_79.slots.default;
    const __VLS_80 = {}.View;
    /** @type {[typeof __VLS_components.View, ]} */ ;
    // @ts-ignore
    const __VLS_81 = __VLS_asFunctionalComponent(__VLS_80, new __VLS_80({}));
    const __VLS_82 = __VLS_81({}, ...__VLS_functionalComponentArgsRest(__VLS_81));
    var __VLS_79;
    var __VLS_71;
    var __VLS_51;
    var __VLS_19;
    var __VLS_7;
}
else {
    const __VLS_84 = {}.ElResult;
    /** @type {[typeof __VLS_components.ElResult, typeof __VLS_components.elResult, typeof __VLS_components.ElResult, typeof __VLS_components.elResult, ]} */ ;
    // @ts-ignore
    const __VLS_85 = __VLS_asFunctionalComponent(__VLS_84, new __VLS_84({
        icon: "info",
        title: "暂无待执行操作",
        subTitle: "系统将在检测到需要操作时自动生成操作清单",
    }));
    const __VLS_86 = __VLS_85({
        icon: "info",
        title: "暂无待执行操作",
        subTitle: "系统将在检测到需要操作时自动生成操作清单",
    }, ...__VLS_functionalComponentArgsRest(__VLS_85));
    __VLS_87.slots.default;
    {
        const { extra: __VLS_thisSlot } = __VLS_87.slots;
        const __VLS_88 = {}.ElButton;
        /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
        // @ts-ignore
        const __VLS_89 = __VLS_asFunctionalComponent(__VLS_88, new __VLS_88({
            ...{ 'onClick': {} },
            type: "primary",
        }));
        const __VLS_90 = __VLS_89({
            ...{ 'onClick': {} },
            type: "primary",
        }, ...__VLS_functionalComponentArgsRest(__VLS_89));
        let __VLS_92;
        let __VLS_93;
        let __VLS_94;
        const __VLS_95 = {
            onClick: (__VLS_ctx.refreshOperations)
        };
        __VLS_91.slots.default;
        var __VLS_91;
    }
    var __VLS_87;
}
const __VLS_96 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_97 = __VLS_asFunctionalComponent(__VLS_96, new __VLS_96({
    header: "信号等级与冲突处理",
    ...{ class: "signal-management" },
    ...{ style: {} },
}));
const __VLS_98 = __VLS_97({
    header: "信号等级与冲突处理",
    ...{ class: "signal-management" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_97));
__VLS_99.slots.default;
const __VLS_100 = {}.ElTabs;
/** @type {[typeof __VLS_components.ElTabs, typeof __VLS_components.elTabs, typeof __VLS_components.ElTabs, typeof __VLS_components.elTabs, ]} */ ;
// @ts-ignore
const __VLS_101 = __VLS_asFunctionalComponent(__VLS_100, new __VLS_100({
    modelValue: (__VLS_ctx.activeSignalTab),
}));
const __VLS_102 = __VLS_101({
    modelValue: (__VLS_ctx.activeSignalTab),
}, ...__VLS_functionalComponentArgsRest(__VLS_101));
__VLS_103.slots.default;
const __VLS_104 = {}.ElTabPane;
/** @type {[typeof __VLS_components.ElTabPane, typeof __VLS_components.elTabPane, typeof __VLS_components.ElTabPane, typeof __VLS_components.elTabPane, ]} */ ;
// @ts-ignore
const __VLS_105 = __VLS_asFunctionalComponent(__VLS_104, new __VLS_104({
    label: "信号等级管理",
    name: "levels",
}));
const __VLS_106 = __VLS_105({
    label: "信号等级管理",
    name: "levels",
}, ...__VLS_functionalComponentArgsRest(__VLS_105));
__VLS_107.slots.default;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "signal-content" },
});
const __VLS_108 = {}.ElDescriptions;
/** @type {[typeof __VLS_components.ElDescriptions, typeof __VLS_components.elDescriptions, typeof __VLS_components.ElDescriptions, typeof __VLS_components.elDescriptions, ]} */ ;
// @ts-ignore
const __VLS_109 = __VLS_asFunctionalComponent(__VLS_108, new __VLS_108({
    title: "信号等级定义",
    column: (2),
    border: true,
}));
const __VLS_110 = __VLS_109({
    title: "信号等级定义",
    column: (2),
    border: true,
}, ...__VLS_functionalComponentArgsRest(__VLS_109));
__VLS_111.slots.default;
const __VLS_112 = {}.ElDescriptionsItem;
/** @type {[typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, ]} */ ;
// @ts-ignore
const __VLS_113 = __VLS_asFunctionalComponent(__VLS_112, new __VLS_112({
    label: "L1级信号",
}));
const __VLS_114 = __VLS_113({
    label: "L1级信号",
}, ...__VLS_functionalComponentArgsRest(__VLS_113));
__VLS_115.slots.default;
var __VLS_115;
const __VLS_116 = {}.ElDescriptionsItem;
/** @type {[typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, ]} */ ;
// @ts-ignore
const __VLS_117 = __VLS_asFunctionalComponent(__VLS_116, new __VLS_116({
    label: "L2级信号",
}));
const __VLS_118 = __VLS_117({
    label: "L2级信号",
}, ...__VLS_functionalComponentArgsRest(__VLS_117));
__VLS_119.slots.default;
var __VLS_119;
const __VLS_120 = {}.ElDescriptionsItem;
/** @type {[typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, ]} */ ;
// @ts-ignore
const __VLS_121 = __VLS_asFunctionalComponent(__VLS_120, new __VLS_120({
    label: "L3级信号",
}));
const __VLS_122 = __VLS_121({
    label: "L3级信号",
}, ...__VLS_functionalComponentArgsRest(__VLS_121));
__VLS_123.slots.default;
var __VLS_123;
const __VLS_124 = {}.ElDescriptionsItem;
/** @type {[typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, ]} */ ;
// @ts-ignore
const __VLS_125 = __VLS_asFunctionalComponent(__VLS_124, new __VLS_124({
    label: "L4级信号",
}));
const __VLS_126 = __VLS_125({
    label: "L4级信号",
}, ...__VLS_functionalComponentArgsRest(__VLS_125));
__VLS_127.slots.default;
var __VLS_127;
var __VLS_111;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ style: {} },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
var __VLS_107;
const __VLS_128 = {}.ElTabPane;
/** @type {[typeof __VLS_components.ElTabPane, typeof __VLS_components.elTabPane, typeof __VLS_components.ElTabPane, typeof __VLS_components.elTabPane, ]} */ ;
// @ts-ignore
const __VLS_129 = __VLS_asFunctionalComponent(__VLS_128, new __VLS_128({
    label: "冲突处理机制",
    name: "conflicts",
}));
const __VLS_130 = __VLS_129({
    label: "冲突处理机制",
    name: "conflicts",
}, ...__VLS_functionalComponentArgsRest(__VLS_129));
__VLS_131.slots.default;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "conflict-content" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
const __VLS_132 = {}.ElDescriptions;
/** @type {[typeof __VLS_components.ElDescriptions, typeof __VLS_components.elDescriptions, typeof __VLS_components.ElDescriptions, typeof __VLS_components.elDescriptions, ]} */ ;
// @ts-ignore
const __VLS_133 = __VLS_asFunctionalComponent(__VLS_132, new __VLS_132({
    column: (1),
    border: true,
}));
const __VLS_134 = __VLS_133({
    column: (1),
    border: true,
}, ...__VLS_functionalComponentArgsRest(__VLS_133));
__VLS_135.slots.default;
const __VLS_136 = {}.ElDescriptionsItem;
/** @type {[typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, ]} */ ;
// @ts-ignore
const __VLS_137 = __VLS_asFunctionalComponent(__VLS_136, new __VLS_136({
    label: "L2或更高级别信号",
}));
const __VLS_138 = __VLS_137({
    label: "L2或更高级别信号",
}, ...__VLS_functionalComponentArgsRest(__VLS_137));
__VLS_139.slots.default;
var __VLS_139;
const __VLS_140 = {}.ElDescriptionsItem;
/** @type {[typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, typeof __VLS_components.ElDescriptionsItem, typeof __VLS_components.elDescriptionsItem, ]} */ ;
// @ts-ignore
const __VLS_141 = __VLS_asFunctionalComponent(__VLS_140, new __VLS_140({
    label: "L1级信号",
}));
const __VLS_142 = __VLS_141({
    label: "L1级信号",
}, ...__VLS_functionalComponentArgsRest(__VLS_141));
__VLS_143.slots.default;
var __VLS_143;
var __VLS_135;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ style: {} },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
var __VLS_131;
var __VLS_103;
var __VLS_99;
const __VLS_144 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_145 = __VLS_asFunctionalComponent(__VLS_144, new __VLS_144({
    header: "执行反馈记录",
    ...{ class: "feedback-record" },
    ...{ style: {} },
}));
const __VLS_146 = __VLS_145({
    header: "执行反馈记录",
    ...{ class: "feedback-record" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_145));
__VLS_147.slots.default;
const __VLS_148 = {}.ElTable;
/** @type {[typeof __VLS_components.ElTable, typeof __VLS_components.elTable, typeof __VLS_components.ElTable, typeof __VLS_components.elTable, ]} */ ;
// @ts-ignore
const __VLS_149 = __VLS_asFunctionalComponent(__VLS_148, new __VLS_148({
    data: (__VLS_ctx.feedbackRecords),
    ...{ style: {} },
}));
const __VLS_150 = __VLS_149({
    data: (__VLS_ctx.feedbackRecords),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_149));
__VLS_151.slots.default;
const __VLS_152 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_153 = __VLS_asFunctionalComponent(__VLS_152, new __VLS_152({
    prop: "date",
    label: "执行日期",
    width: "120",
}));
const __VLS_154 = __VLS_153({
    prop: "date",
    label: "执行日期",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_153));
const __VLS_156 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_157 = __VLS_asFunctionalComponent(__VLS_156, new __VLS_156({
    prop: "type",
    label: "操作类型",
    width: "100",
}));
const __VLS_158 = __VLS_157({
    prop: "type",
    label: "操作类型",
    width: "100",
}, ...__VLS_functionalComponentArgsRest(__VLS_157));
__VLS_159.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_159.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_160 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_161 = __VLS_asFunctionalComponent(__VLS_160, new __VLS_160({
        type: (__VLS_ctx.getOperationAlertType(row.type)),
        size: "small",
    }));
    const __VLS_162 = __VLS_161({
        type: (__VLS_ctx.getOperationAlertType(row.type)),
        size: "small",
    }, ...__VLS_functionalComponentArgsRest(__VLS_161));
    __VLS_163.slots.default;
    (row.type);
    var __VLS_163;
}
var __VLS_159;
const __VLS_164 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_165 = __VLS_asFunctionalComponent(__VLS_164, new __VLS_164({
    prop: "status",
    label: "执行状态",
    width: "100",
}));
const __VLS_166 = __VLS_165({
    prop: "status",
    label: "执行状态",
    width: "100",
}, ...__VLS_functionalComponentArgsRest(__VLS_165));
__VLS_167.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_167.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_168 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_169 = __VLS_asFunctionalComponent(__VLS_168, new __VLS_168({
        type: (row.status === '已完成' ? 'success' : 'warning'),
        size: "small",
    }));
    const __VLS_170 = __VLS_169({
        type: (row.status === '已完成' ? 'success' : 'warning'),
        size: "small",
    }, ...__VLS_functionalComponentArgsRest(__VLS_169));
    __VLS_171.slots.default;
    (row.status);
    var __VLS_171;
}
var __VLS_167;
const __VLS_172 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_173 = __VLS_asFunctionalComponent(__VLS_172, new __VLS_172({
    prop: "actions",
    label: "操作内容",
}));
const __VLS_174 = __VLS_173({
    prop: "actions",
    label: "操作内容",
}, ...__VLS_functionalComponentArgsRest(__VLS_173));
const __VLS_176 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_177 = __VLS_asFunctionalComponent(__VLS_176, new __VLS_176({
    prop: "feedback",
    label: "反馈说明",
}));
const __VLS_178 = __VLS_177({
    prop: "feedback",
    label: "反馈说明",
}, ...__VLS_functionalComponentArgsRest(__VLS_177));
const __VLS_180 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_181 = __VLS_asFunctionalComponent(__VLS_180, new __VLS_180({
    label: "操作",
    width: "120",
}));
const __VLS_182 = __VLS_181({
    label: "操作",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_181));
__VLS_183.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_183.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_184 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_185 = __VLS_asFunctionalComponent(__VLS_184, new __VLS_184({
        ...{ 'onClick': {} },
        size: "small",
    }));
    const __VLS_186 = __VLS_185({
        ...{ 'onClick': {} },
        size: "small",
    }, ...__VLS_functionalComponentArgsRest(__VLS_185));
    let __VLS_188;
    let __VLS_189;
    let __VLS_190;
    const __VLS_191 = {
        onClick: (...[$event]) => {
            __VLS_ctx.viewFeedbackDetail(row);
        }
    };
    __VLS_187.slots.default;
    var __VLS_187;
}
var __VLS_183;
var __VLS_151;
var __VLS_147;
const __VLS_192 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_193 = __VLS_asFunctionalComponent(__VLS_192, new __VLS_192({
    header: "手动记录反馈",
    ...{ class: "manual-feedback" },
    ...{ style: {} },
}));
const __VLS_194 = __VLS_193({
    header: "手动记录反馈",
    ...{ class: "manual-feedback" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_193));
__VLS_195.slots.default;
const __VLS_196 = {}.ElForm;
/** @type {[typeof __VLS_components.ElForm, typeof __VLS_components.elForm, typeof __VLS_components.ElForm, typeof __VLS_components.elForm, ]} */ ;
// @ts-ignore
const __VLS_197 = __VLS_asFunctionalComponent(__VLS_196, new __VLS_196({
    model: (__VLS_ctx.manualFeedback),
    labelWidth: "100px",
}));
const __VLS_198 = __VLS_197({
    model: (__VLS_ctx.manualFeedback),
    labelWidth: "100px",
}, ...__VLS_functionalComponentArgsRest(__VLS_197));
__VLS_199.slots.default;
const __VLS_200 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_201 = __VLS_asFunctionalComponent(__VLS_200, new __VLS_200({
    label: "操作类型",
}));
const __VLS_202 = __VLS_201({
    label: "操作类型",
}, ...__VLS_functionalComponentArgsRest(__VLS_201));
__VLS_203.slots.default;
const __VLS_204 = {}.ElSelect;
/** @type {[typeof __VLS_components.ElSelect, typeof __VLS_components.elSelect, typeof __VLS_components.ElSelect, typeof __VLS_components.elSelect, ]} */ ;
// @ts-ignore
const __VLS_205 = __VLS_asFunctionalComponent(__VLS_204, new __VLS_204({
    modelValue: (__VLS_ctx.manualFeedback.type),
    placeholder: "选择操作类型",
}));
const __VLS_206 = __VLS_205({
    modelValue: (__VLS_ctx.manualFeedback.type),
    placeholder: "选择操作类型",
}, ...__VLS_functionalComponentArgsRest(__VLS_205));
__VLS_207.slots.default;
const __VLS_208 = {}.ElOption;
/** @type {[typeof __VLS_components.ElOption, typeof __VLS_components.elOption, ]} */ ;
// @ts-ignore
const __VLS_209 = __VLS_asFunctionalComponent(__VLS_208, new __VLS_208({
    label: "阈值再平衡",
    value: "threshold",
}));
const __VLS_210 = __VLS_209({
    label: "阈值再平衡",
    value: "threshold",
}, ...__VLS_functionalComponentArgsRest(__VLS_209));
const __VLS_212 = {}.ElOption;
/** @type {[typeof __VLS_components.ElOption, typeof __VLS_components.elOption, ]} */ ;
// @ts-ignore
const __VLS_213 = __VLS_asFunctionalComponent(__VLS_212, new __VLS_212({
    label: "季度定投",
    value: "quarterly",
}));
const __VLS_214 = __VLS_213({
    label: "季度定投",
    value: "quarterly",
}, ...__VLS_functionalComponentArgsRest(__VLS_213));
const __VLS_216 = {}.ElOption;
/** @type {[typeof __VLS_components.ElOption, typeof __VLS_components.elOption, ]} */ ;
// @ts-ignore
const __VLS_217 = __VLS_asFunctionalComponent(__VLS_216, new __VLS_216({
    label: "年度再平衡",
    value: "annual",
}));
const __VLS_218 = __VLS_217({
    label: "年度再平衡",
    value: "annual",
}, ...__VLS_functionalComponentArgsRest(__VLS_217));
const __VLS_220 = {}.ElOption;
/** @type {[typeof __VLS_components.ElOption, typeof __VLS_components.elOption, ]} */ ;
// @ts-ignore
const __VLS_221 = __VLS_asFunctionalComponent(__VLS_220, new __VLS_220({
    label: "风控操作",
    value: "risk",
}));
const __VLS_222 = __VLS_221({
    label: "风控操作",
    value: "risk",
}, ...__VLS_functionalComponentArgsRest(__VLS_221));
var __VLS_207;
var __VLS_203;
const __VLS_224 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_225 = __VLS_asFunctionalComponent(__VLS_224, new __VLS_224({
    label: "执行日期",
}));
const __VLS_226 = __VLS_225({
    label: "执行日期",
}, ...__VLS_functionalComponentArgsRest(__VLS_225));
__VLS_227.slots.default;
const __VLS_228 = {}.ElDatePicker;
/** @type {[typeof __VLS_components.ElDatePicker, typeof __VLS_components.elDatePicker, ]} */ ;
// @ts-ignore
const __VLS_229 = __VLS_asFunctionalComponent(__VLS_228, new __VLS_228({
    modelValue: (__VLS_ctx.manualFeedback.date),
    type: "date",
    placeholder: "选择执行日期",
}));
const __VLS_230 = __VLS_229({
    modelValue: (__VLS_ctx.manualFeedback.date),
    type: "date",
    placeholder: "选择执行日期",
}, ...__VLS_functionalComponentArgsRest(__VLS_229));
var __VLS_227;
const __VLS_232 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_233 = __VLS_asFunctionalComponent(__VLS_232, new __VLS_232({
    label: "操作内容",
}));
const __VLS_234 = __VLS_233({
    label: "操作内容",
}, ...__VLS_functionalComponentArgsRest(__VLS_233));
__VLS_235.slots.default;
const __VLS_236 = {}.ElInput;
/** @type {[typeof __VLS_components.ElInput, typeof __VLS_components.elInput, ]} */ ;
// @ts-ignore
const __VLS_237 = __VLS_asFunctionalComponent(__VLS_236, new __VLS_236({
    modelValue: (__VLS_ctx.manualFeedback.actions),
    type: "textarea",
    rows: (2),
    placeholder: "描述具体操作内容",
}));
const __VLS_238 = __VLS_237({
    modelValue: (__VLS_ctx.manualFeedback.actions),
    type: "textarea",
    rows: (2),
    placeholder: "描述具体操作内容",
}, ...__VLS_functionalComponentArgsRest(__VLS_237));
var __VLS_235;
const __VLS_240 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_241 = __VLS_asFunctionalComponent(__VLS_240, new __VLS_240({
    label: "反馈说明",
}));
const __VLS_242 = __VLS_241({
    label: "反馈说明",
}, ...__VLS_functionalComponentArgsRest(__VLS_241));
__VLS_243.slots.default;
const __VLS_244 = {}.ElInput;
/** @type {[typeof __VLS_components.ElInput, typeof __VLS_components.elInput, ]} */ ;
// @ts-ignore
const __VLS_245 = __VLS_asFunctionalComponent(__VLS_244, new __VLS_244({
    modelValue: (__VLS_ctx.manualFeedback.feedback),
    type: "textarea",
    rows: (3),
    placeholder: "记录执行情况、遇到的问题等",
}));
const __VLS_246 = __VLS_245({
    modelValue: (__VLS_ctx.manualFeedback.feedback),
    type: "textarea",
    rows: (3),
    placeholder: "记录执行情况、遇到的问题等",
}, ...__VLS_functionalComponentArgsRest(__VLS_245));
var __VLS_243;
const __VLS_248 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_249 = __VLS_asFunctionalComponent(__VLS_248, new __VLS_248({}));
const __VLS_250 = __VLS_249({}, ...__VLS_functionalComponentArgsRest(__VLS_249));
__VLS_251.slots.default;
const __VLS_252 = {}.ElButton;
/** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
// @ts-ignore
const __VLS_253 = __VLS_asFunctionalComponent(__VLS_252, new __VLS_252({
    ...{ 'onClick': {} },
    type: "primary",
}));
const __VLS_254 = __VLS_253({
    ...{ 'onClick': {} },
    type: "primary",
}, ...__VLS_functionalComponentArgsRest(__VLS_253));
let __VLS_256;
let __VLS_257;
let __VLS_258;
const __VLS_259 = {
    onClick: (__VLS_ctx.submitManualFeedback)
};
__VLS_255.slots.default;
var __VLS_255;
var __VLS_251;
var __VLS_199;
var __VLS_195;
var __VLS_3;
/** @type {__VLS_StyleScopedClasses['operation-container']} */ ;
/** @type {__VLS_StyleScopedClasses['operation-card']} */ ;
/** @type {__VLS_StyleScopedClasses['current-operation']} */ ;
/** @type {__VLS_StyleScopedClasses['operation-details']} */ ;
/** @type {__VLS_StyleScopedClasses['execution-window']} */ ;
/** @type {__VLS_StyleScopedClasses['action-buttons']} */ ;
/** @type {__VLS_StyleScopedClasses['signal-management']} */ ;
/** @type {__VLS_StyleScopedClasses['signal-content']} */ ;
/** @type {__VLS_StyleScopedClasses['conflict-content']} */ ;
/** @type {__VLS_StyleScopedClasses['feedback-record']} */ ;
/** @type {__VLS_StyleScopedClasses['manual-feedback']} */ ;
var __VLS_dollars;
const __VLS_self = (await import('vue')).defineComponent({
    setup() {
        return {
            activeSignalTab: activeSignalTab,
            currentOperation: currentOperation,
            feedbackRecords: feedbackRecords,
            manualFeedback: manualFeedback,
            getOperationAlertType: getOperationAlertType,
            startExecution: startExecution,
            reviewOperation: reviewOperation,
            refreshOperations: refreshOperations,
            viewFeedbackDetail: viewFeedbackDetail,
            submitManualFeedback: submitManualFeedback,
        };
    },
});
export default (await import('vue')).defineComponent({
    setup() {
        return {};
    },
});
; /* PartiallyEnd: #4569/main.vue */
