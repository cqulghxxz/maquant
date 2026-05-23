import { ref, onMounted } from 'vue';
import { ElMessage } from 'element-plus';
// 推送服务状态
const pushServiceStatus = ref(true);
const lastPushTime = ref('2024-01-15 15:30:00');
const todayPushCount = ref(3);
// 推送配置
const pushConfig = ref({
    pushTime: '15:30',
    pushLevel: 'important'
});
// 推送历史
const pushHistory = ref([
    {
        time: '2024-01-15 15:30:00',
        type: '再平衡信号',
        content: '检测到510330.XSHG权重突破容忍区间，建议执行阈值再平衡',
        status: '已发送'
    },
    {
        time: '2024-01-15 09:30:00',
        type: '观察信号',
        content: '所有资产权重均在容忍区间内，无需操作',
        status: '已发送'
    },
    {
        time: '2024-01-14 15:30:00',
        type: '风控信号',
        content: '组合整体回撤达到15%，触发黄色预警',
        status: '发送失败'
    }
]);
// 手动推送
const manualPush = ref({
    type: '',
    content: ''
});
// 方法
const togglePushService = () => {
    pushServiceStatus.value = !pushServiceStatus.value;
    ElMessage.success(`推送服务${pushServiceStatus.value ? '已启动' : '已停止'}`);
};
const savePushConfig = () => {
    ElMessage.success('推送配置已保存');
};
const getSignalTypeTag = (type) => {
    const typeMap = {
        '观察信号': 'info',
        '再平衡信号': 'warning',
        '风控信号': 'danger'
    };
    return typeMap[type] || 'info';
};
const resendPush = (row) => {
    row.status = '已发送';
    ElMessage.success('推送已重发');
};
const sendManualPush = () => {
    if (!manualPush.value.type || !manualPush.value.content) {
        ElMessage.warning('请选择推送类型并输入内容');
        return;
    }
    const typeMap = {
        'observe': '观察信号',
        'rebalance': '再平衡信号',
        'risk': '风控信号'
    };
    pushHistory.value.unshift({
        time: new Date().toLocaleString(),
        type: typeMap[manualPush.value.type],
        content: manualPush.value.content,
        status: '已发送'
    });
    ElMessage.success('测试推送已发送');
    manualPush.value = { type: '', content: '' };
};
onMounted(() => {
    console.log('微信推送服务页面已加载');
});
debugger; /* PartiallyEnd: #3632/scriptSetup.vue */
const __VLS_ctx = {};
let __VLS_components;
let __VLS_directives;
/** @type {__VLS_StyleScopedClasses['status-info']} */ ;
// CSS variable injection 
// CSS variable injection end 
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "wechat-push-container" },
});
const __VLS_0 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_1 = __VLS_asFunctionalComponent(__VLS_0, new __VLS_0({
    header: "微信推送服务",
    ...{ class: "push-service-card" },
}));
const __VLS_2 = __VLS_1({
    header: "微信推送服务",
    ...{ class: "push-service-card" },
}, ...__VLS_functionalComponentArgsRest(__VLS_1));
__VLS_3.slots.default;
const __VLS_4 = {}.ElRow;
/** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
// @ts-ignore
const __VLS_5 = __VLS_asFunctionalComponent(__VLS_4, new __VLS_4({
    gutter: (20),
    ...{ class: "service-status" },
}));
const __VLS_6 = __VLS_5({
    gutter: (20),
    ...{ class: "service-status" },
}, ...__VLS_functionalComponentArgsRest(__VLS_5));
__VLS_7.slots.default;
const __VLS_8 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_9 = __VLS_asFunctionalComponent(__VLS_8, new __VLS_8({
    span: (12),
}));
const __VLS_10 = __VLS_9({
    span: (12),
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
    ...{ class: "status-content" },
});
const __VLS_16 = {}.ElTag;
/** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
// @ts-ignore
const __VLS_17 = __VLS_asFunctionalComponent(__VLS_16, new __VLS_16({
    type: (__VLS_ctx.pushServiceStatus ? 'success' : 'danger'),
    size: "large",
}));
const __VLS_18 = __VLS_17({
    type: (__VLS_ctx.pushServiceStatus ? 'success' : 'danger'),
    size: "large",
}, ...__VLS_functionalComponentArgsRest(__VLS_17));
__VLS_19.slots.default;
(__VLS_ctx.pushServiceStatus ? '运行中' : '已停止');
var __VLS_19;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "status-info" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
(__VLS_ctx.lastPushTime);
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
(__VLS_ctx.todayPushCount);
const __VLS_20 = {}.ElButton;
/** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
// @ts-ignore
const __VLS_21 = __VLS_asFunctionalComponent(__VLS_20, new __VLS_20({
    ...{ 'onClick': {} },
    type: (__VLS_ctx.pushServiceStatus ? 'danger' : 'success'),
    ...{ style: {} },
}));
const __VLS_22 = __VLS_21({
    ...{ 'onClick': {} },
    type: (__VLS_ctx.pushServiceStatus ? 'danger' : 'success'),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_21));
let __VLS_24;
let __VLS_25;
let __VLS_26;
const __VLS_27 = {
    onClick: (__VLS_ctx.togglePushService)
};
__VLS_23.slots.default;
(__VLS_ctx.pushServiceStatus ? '停止服务' : '启动服务');
var __VLS_23;
var __VLS_15;
var __VLS_11;
const __VLS_28 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_29 = __VLS_asFunctionalComponent(__VLS_28, new __VLS_28({
    span: (12),
}));
const __VLS_30 = __VLS_29({
    span: (12),
}, ...__VLS_functionalComponentArgsRest(__VLS_29));
__VLS_31.slots.default;
const __VLS_32 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_33 = __VLS_asFunctionalComponent(__VLS_32, new __VLS_32({
    shadow: "hover",
}));
const __VLS_34 = __VLS_33({
    shadow: "hover",
}, ...__VLS_functionalComponentArgsRest(__VLS_33));
__VLS_35.slots.default;
{
    const { header: __VLS_thisSlot } = __VLS_35.slots;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ style: {} },
    });
}
const __VLS_36 = {}.ElForm;
/** @type {[typeof __VLS_components.ElForm, typeof __VLS_components.elForm, typeof __VLS_components.ElForm, typeof __VLS_components.elForm, ]} */ ;
// @ts-ignore
const __VLS_37 = __VLS_asFunctionalComponent(__VLS_36, new __VLS_36({
    model: (__VLS_ctx.pushConfig),
    labelWidth: "120px",
}));
const __VLS_38 = __VLS_37({
    model: (__VLS_ctx.pushConfig),
    labelWidth: "120px",
}, ...__VLS_functionalComponentArgsRest(__VLS_37));
__VLS_39.slots.default;
const __VLS_40 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_41 = __VLS_asFunctionalComponent(__VLS_40, new __VLS_40({
    label: "推送时间",
}));
const __VLS_42 = __VLS_41({
    label: "推送时间",
}, ...__VLS_functionalComponentArgsRest(__VLS_41));
__VLS_43.slots.default;
const __VLS_44 = {}.ElTimePicker;
/** @type {[typeof __VLS_components.ElTimePicker, typeof __VLS_components.elTimePicker, ]} */ ;
// @ts-ignore
const __VLS_45 = __VLS_asFunctionalComponent(__VLS_44, new __VLS_44({
    modelValue: (__VLS_ctx.pushConfig.pushTime),
    placeholder: "选择推送时间",
    format: "HH:mm",
    valueFormat: "HH:mm",
}));
const __VLS_46 = __VLS_45({
    modelValue: (__VLS_ctx.pushConfig.pushTime),
    placeholder: "选择推送时间",
    format: "HH:mm",
    valueFormat: "HH:mm",
}, ...__VLS_functionalComponentArgsRest(__VLS_45));
var __VLS_43;
const __VLS_48 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_49 = __VLS_asFunctionalComponent(__VLS_48, new __VLS_48({
    label: "推送级别",
}));
const __VLS_50 = __VLS_49({
    label: "推送级别",
}, ...__VLS_functionalComponentArgsRest(__VLS_49));
__VLS_51.slots.default;
const __VLS_52 = {}.ElSelect;
/** @type {[typeof __VLS_components.ElSelect, typeof __VLS_components.elSelect, typeof __VLS_components.ElSelect, typeof __VLS_components.elSelect, ]} */ ;
// @ts-ignore
const __VLS_53 = __VLS_asFunctionalComponent(__VLS_52, new __VLS_52({
    modelValue: (__VLS_ctx.pushConfig.pushLevel),
    placeholder: "选择推送级别",
}));
const __VLS_54 = __VLS_53({
    modelValue: (__VLS_ctx.pushConfig.pushLevel),
    placeholder: "选择推送级别",
}, ...__VLS_functionalComponentArgsRest(__VLS_53));
__VLS_55.slots.default;
const __VLS_56 = {}.ElOption;
/** @type {[typeof __VLS_components.ElOption, typeof __VLS_components.elOption, ]} */ ;
// @ts-ignore
const __VLS_57 = __VLS_asFunctionalComponent(__VLS_56, new __VLS_56({
    label: "仅关键信号",
    value: "critical",
}));
const __VLS_58 = __VLS_57({
    label: "仅关键信号",
    value: "critical",
}, ...__VLS_functionalComponentArgsRest(__VLS_57));
const __VLS_60 = {}.ElOption;
/** @type {[typeof __VLS_components.ElOption, typeof __VLS_components.elOption, ]} */ ;
// @ts-ignore
const __VLS_61 = __VLS_asFunctionalComponent(__VLS_60, new __VLS_60({
    label: "重要信号",
    value: "important",
}));
const __VLS_62 = __VLS_61({
    label: "重要信号",
    value: "important",
}, ...__VLS_functionalComponentArgsRest(__VLS_61));
const __VLS_64 = {}.ElOption;
/** @type {[typeof __VLS_components.ElOption, typeof __VLS_components.elOption, ]} */ ;
// @ts-ignore
const __VLS_65 = __VLS_asFunctionalComponent(__VLS_64, new __VLS_64({
    label: "所有信号",
    value: "all",
}));
const __VLS_66 = __VLS_65({
    label: "所有信号",
    value: "all",
}, ...__VLS_functionalComponentArgsRest(__VLS_65));
var __VLS_55;
var __VLS_51;
const __VLS_68 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_69 = __VLS_asFunctionalComponent(__VLS_68, new __VLS_68({}));
const __VLS_70 = __VLS_69({}, ...__VLS_functionalComponentArgsRest(__VLS_69));
__VLS_71.slots.default;
const __VLS_72 = {}.ElButton;
/** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
// @ts-ignore
const __VLS_73 = __VLS_asFunctionalComponent(__VLS_72, new __VLS_72({
    ...{ 'onClick': {} },
    type: "primary",
}));
const __VLS_74 = __VLS_73({
    ...{ 'onClick': {} },
    type: "primary",
}, ...__VLS_functionalComponentArgsRest(__VLS_73));
let __VLS_76;
let __VLS_77;
let __VLS_78;
const __VLS_79 = {
    onClick: (__VLS_ctx.savePushConfig)
};
__VLS_75.slots.default;
var __VLS_75;
var __VLS_71;
var __VLS_39;
var __VLS_35;
var __VLS_31;
var __VLS_7;
const __VLS_80 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_81 = __VLS_asFunctionalComponent(__VLS_80, new __VLS_80({
    header: "信号推送历史",
    ...{ class: "push-history" },
    ...{ style: {} },
}));
const __VLS_82 = __VLS_81({
    header: "信号推送历史",
    ...{ class: "push-history" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_81));
__VLS_83.slots.default;
const __VLS_84 = {}.ElTable;
/** @type {[typeof __VLS_components.ElTable, typeof __VLS_components.elTable, typeof __VLS_components.ElTable, typeof __VLS_components.elTable, ]} */ ;
// @ts-ignore
const __VLS_85 = __VLS_asFunctionalComponent(__VLS_84, new __VLS_84({
    data: (__VLS_ctx.pushHistory),
    ...{ style: {} },
}));
const __VLS_86 = __VLS_85({
    data: (__VLS_ctx.pushHistory),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_85));
__VLS_87.slots.default;
const __VLS_88 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_89 = __VLS_asFunctionalComponent(__VLS_88, new __VLS_88({
    prop: "time",
    label: "推送时间",
    width: "180",
}));
const __VLS_90 = __VLS_89({
    prop: "time",
    label: "推送时间",
    width: "180",
}, ...__VLS_functionalComponentArgsRest(__VLS_89));
const __VLS_92 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_93 = __VLS_asFunctionalComponent(__VLS_92, new __VLS_92({
    prop: "type",
    label: "信号类型",
    width: "120",
}));
const __VLS_94 = __VLS_93({
    prop: "type",
    label: "信号类型",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_93));
__VLS_95.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_95.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_96 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_97 = __VLS_asFunctionalComponent(__VLS_96, new __VLS_96({
        type: (__VLS_ctx.getSignalTypeTag(row.type)),
    }));
    const __VLS_98 = __VLS_97({
        type: (__VLS_ctx.getSignalTypeTag(row.type)),
    }, ...__VLS_functionalComponentArgsRest(__VLS_97));
    __VLS_99.slots.default;
    (row.type);
    var __VLS_99;
}
var __VLS_95;
const __VLS_100 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_101 = __VLS_asFunctionalComponent(__VLS_100, new __VLS_100({
    prop: "content",
    label: "推送内容",
}));
const __VLS_102 = __VLS_101({
    prop: "content",
    label: "推送内容",
}, ...__VLS_functionalComponentArgsRest(__VLS_101));
const __VLS_104 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_105 = __VLS_asFunctionalComponent(__VLS_104, new __VLS_104({
    prop: "status",
    label: "状态",
    width: "100",
}));
const __VLS_106 = __VLS_105({
    prop: "status",
    label: "状态",
    width: "100",
}, ...__VLS_functionalComponentArgsRest(__VLS_105));
__VLS_107.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_107.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_108 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_109 = __VLS_asFunctionalComponent(__VLS_108, new __VLS_108({
        type: (row.status === '已发送' ? 'success' : 'warning'),
    }));
    const __VLS_110 = __VLS_109({
        type: (row.status === '已发送' ? 'success' : 'warning'),
    }, ...__VLS_functionalComponentArgsRest(__VLS_109));
    __VLS_111.slots.default;
    (row.status);
    var __VLS_111;
}
var __VLS_107;
const __VLS_112 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_113 = __VLS_asFunctionalComponent(__VLS_112, new __VLS_112({
    label: "操作",
    width: "120",
}));
const __VLS_114 = __VLS_113({
    label: "操作",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_113));
__VLS_115.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_115.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    if (row.status !== '已发送') {
        const __VLS_116 = {}.ElButton;
        /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
        // @ts-ignore
        const __VLS_117 = __VLS_asFunctionalComponent(__VLS_116, new __VLS_116({
            ...{ 'onClick': {} },
            size: "small",
        }));
        const __VLS_118 = __VLS_117({
            ...{ 'onClick': {} },
            size: "small",
        }, ...__VLS_functionalComponentArgsRest(__VLS_117));
        let __VLS_120;
        let __VLS_121;
        let __VLS_122;
        const __VLS_123 = {
            onClick: (...[$event]) => {
                if (!(row.status !== '已发送'))
                    return;
                __VLS_ctx.resendPush(row);
            }
        };
        __VLS_119.slots.default;
        var __VLS_119;
    }
}
var __VLS_115;
var __VLS_87;
var __VLS_83;
const __VLS_124 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_125 = __VLS_asFunctionalComponent(__VLS_124, new __VLS_124({
    header: "手动推送测试",
    ...{ class: "manual-push" },
    ...{ style: {} },
}));
const __VLS_126 = __VLS_125({
    header: "手动推送测试",
    ...{ class: "manual-push" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_125));
__VLS_127.slots.default;
const __VLS_128 = {}.ElForm;
/** @type {[typeof __VLS_components.ElForm, typeof __VLS_components.elForm, typeof __VLS_components.ElForm, typeof __VLS_components.elForm, ]} */ ;
// @ts-ignore
const __VLS_129 = __VLS_asFunctionalComponent(__VLS_128, new __VLS_128({
    model: (__VLS_ctx.manualPush),
    labelWidth: "100px",
}));
const __VLS_130 = __VLS_129({
    model: (__VLS_ctx.manualPush),
    labelWidth: "100px",
}, ...__VLS_functionalComponentArgsRest(__VLS_129));
__VLS_131.slots.default;
const __VLS_132 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_133 = __VLS_asFunctionalComponent(__VLS_132, new __VLS_132({
    label: "推送类型",
}));
const __VLS_134 = __VLS_133({
    label: "推送类型",
}, ...__VLS_functionalComponentArgsRest(__VLS_133));
__VLS_135.slots.default;
const __VLS_136 = {}.ElSelect;
/** @type {[typeof __VLS_components.ElSelect, typeof __VLS_components.elSelect, typeof __VLS_components.ElSelect, typeof __VLS_components.elSelect, ]} */ ;
// @ts-ignore
const __VLS_137 = __VLS_asFunctionalComponent(__VLS_136, new __VLS_136({
    modelValue: (__VLS_ctx.manualPush.type),
    placeholder: "选择推送类型",
}));
const __VLS_138 = __VLS_137({
    modelValue: (__VLS_ctx.manualPush.type),
    placeholder: "选择推送类型",
}, ...__VLS_functionalComponentArgsRest(__VLS_137));
__VLS_139.slots.default;
const __VLS_140 = {}.ElOption;
/** @type {[typeof __VLS_components.ElOption, typeof __VLS_components.elOption, ]} */ ;
// @ts-ignore
const __VLS_141 = __VLS_asFunctionalComponent(__VLS_140, new __VLS_140({
    label: "观察信号",
    value: "observe",
}));
const __VLS_142 = __VLS_141({
    label: "观察信号",
    value: "observe",
}, ...__VLS_functionalComponentArgsRest(__VLS_141));
const __VLS_144 = {}.ElOption;
/** @type {[typeof __VLS_components.ElOption, typeof __VLS_components.elOption, ]} */ ;
// @ts-ignore
const __VLS_145 = __VLS_asFunctionalComponent(__VLS_144, new __VLS_144({
    label: "再平衡信号",
    value: "rebalance",
}));
const __VLS_146 = __VLS_145({
    label: "再平衡信号",
    value: "rebalance",
}, ...__VLS_functionalComponentArgsRest(__VLS_145));
const __VLS_148 = {}.ElOption;
/** @type {[typeof __VLS_components.ElOption, typeof __VLS_components.elOption, ]} */ ;
// @ts-ignore
const __VLS_149 = __VLS_asFunctionalComponent(__VLS_148, new __VLS_148({
    label: "风控信号",
    value: "risk",
}));
const __VLS_150 = __VLS_149({
    label: "风控信号",
    value: "risk",
}, ...__VLS_functionalComponentArgsRest(__VLS_149));
var __VLS_139;
var __VLS_135;
const __VLS_152 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_153 = __VLS_asFunctionalComponent(__VLS_152, new __VLS_152({
    label: "推送内容",
}));
const __VLS_154 = __VLS_153({
    label: "推送内容",
}, ...__VLS_functionalComponentArgsRest(__VLS_153));
__VLS_155.slots.default;
const __VLS_156 = {}.ElInput;
/** @type {[typeof __VLS_components.ElInput, typeof __VLS_components.elInput, ]} */ ;
// @ts-ignore
const __VLS_157 = __VLS_asFunctionalComponent(__VLS_156, new __VLS_156({
    modelValue: (__VLS_ctx.manualPush.content),
    type: "textarea",
    rows: (3),
    placeholder: "请输入推送内容",
}));
const __VLS_158 = __VLS_157({
    modelValue: (__VLS_ctx.manualPush.content),
    type: "textarea",
    rows: (3),
    placeholder: "请输入推送内容",
}, ...__VLS_functionalComponentArgsRest(__VLS_157));
var __VLS_155;
const __VLS_160 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_161 = __VLS_asFunctionalComponent(__VLS_160, new __VLS_160({}));
const __VLS_162 = __VLS_161({}, ...__VLS_functionalComponentArgsRest(__VLS_161));
__VLS_163.slots.default;
const __VLS_164 = {}.ElButton;
/** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
// @ts-ignore
const __VLS_165 = __VLS_asFunctionalComponent(__VLS_164, new __VLS_164({
    ...{ 'onClick': {} },
    type: "primary",
}));
const __VLS_166 = __VLS_165({
    ...{ 'onClick': {} },
    type: "primary",
}, ...__VLS_functionalComponentArgsRest(__VLS_165));
let __VLS_168;
let __VLS_169;
let __VLS_170;
const __VLS_171 = {
    onClick: (__VLS_ctx.sendManualPush)
};
__VLS_167.slots.default;
var __VLS_167;
var __VLS_163;
var __VLS_131;
var __VLS_127;
var __VLS_3;
/** @type {__VLS_StyleScopedClasses['wechat-push-container']} */ ;
/** @type {__VLS_StyleScopedClasses['push-service-card']} */ ;
/** @type {__VLS_StyleScopedClasses['service-status']} */ ;
/** @type {__VLS_StyleScopedClasses['status-content']} */ ;
/** @type {__VLS_StyleScopedClasses['status-info']} */ ;
/** @type {__VLS_StyleScopedClasses['push-history']} */ ;
/** @type {__VLS_StyleScopedClasses['manual-push']} */ ;
var __VLS_dollars;
const __VLS_self = (await import('vue')).defineComponent({
    setup() {
        return {
            pushServiceStatus: pushServiceStatus,
            lastPushTime: lastPushTime,
            todayPushCount: todayPushCount,
            pushConfig: pushConfig,
            pushHistory: pushHistory,
            manualPush: manualPush,
            togglePushService: togglePushService,
            savePushConfig: savePushConfig,
            getSignalTypeTag: getSignalTypeTag,
            resendPush: resendPush,
            sendManualPush: sendManualPush,
        };
    },
});
export default (await import('vue')).defineComponent({
    setup() {
        return {};
    },
});
; /* PartiallyEnd: #4569/main.vue */
