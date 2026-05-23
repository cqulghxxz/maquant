import { ref, onMounted } from 'vue';
import { ElMessage, ElMessageBox } from 'element-plus';
// 关键法律工具
const legalTools = ref([
    {
        tool: '证券账户指定交易',
        purpose: '确保资产在身后直接过户给指定受益人，避免遗产认证',
        status: '未完成',
        deadline: '立即执行'
    },
    {
        tool: '遗嘱',
        purpose: '作为指定交易的有效补充，处理账户外财产',
        status: '未完成',
        deadline: '1个月内'
    },
    {
        tool: '持久授权书',
        purpose: '确保失能时代理人能合法接管账户',
        status: '未完成',
        deadline: '1个月内'
    }
]);
// 证券账户指定交易配置
const accountDesignation = ref({
    broker: '',
    account: '',
    designationAvailable: 'unknown'
});
const beneficiaries = ref([]);
// 传承执行流程
const executionFlowStep = ref(1);
// 检查清单
const checklistItems = ref([]);
// 方法
const getStatusTagType = (status) => {
    const typeMap = {
        '已完成': 'success',
        '进行中': 'warning',
        '未完成': 'danger'
    };
    return typeMap[status] || 'info';
};
const configureTool = (row) => {
    if (row.status === '未完成') {
        row.status = '进行中';
        ElMessage.success(`开始配置${row.tool}`);
        // 模拟配置过程
        setTimeout(() => {
            row.status = '已完成';
            ElMessage.success(`${row.tool}配置完成`);
        }, 2000);
    }
    else {
        ElMessageBox.alert(`${row.tool}配置详情：\n\n` +
            `状态：${row.status}\n` +
            `目的：${row.purpose}\n` +
            `期限：${row.deadline}`, '工具配置详情');
    }
};
const addBeneficiary = () => {
    ElMessageBox.prompt('请输入受益人姓名', '添加受益人', {
        confirmButtonText: '确定',
        cancelButtonText: '取消'
    }).then(({ value }) => {
        beneficiaries.value.push({
            name: value,
            relationship: '',
            idCard: '',
            percentage: '50%'
        });
        ElMessage.success('受益人已添加');
    });
};
const editBeneficiary = (row) => {
    ElMessageBox.alert(`编辑受益人信息：\n\n` +
        `姓名：${row.name}\n` +
        `关系：${row.relationship}\n` +
        `身份证：${row.idCard}\n` +
        `比例：${row.percentage}`, '受益人信息');
};
const saveDesignation = () => {
    ElMessage.success('指定交易配置已保存');
};
const nextFlowStep = () => {
    if (executionFlowStep.value < 4) {
        executionFlowStep.value++;
    }
    else {
        ElMessage.success('传承执行流程学习完成');
    }
};
onMounted(() => {
    console.log('资产传承页面已加载');
});
debugger; /* PartiallyEnd: #3632/scriptSetup.vue */
const __VLS_ctx = {};
let __VLS_components;
let __VLS_directives;
/** @type {__VLS_StyleScopedClasses['flow-content']} */ ;
/** @type {__VLS_StyleScopedClasses['flow-content']} */ ;
/** @type {__VLS_StyleScopedClasses['flow-content']} */ ;
/** @type {__VLS_StyleScopedClasses['management-guidance']} */ ;
/** @type {__VLS_StyleScopedClasses['system-continuation']} */ ;
/** @type {__VLS_StyleScopedClasses['final-reminder']} */ ;
// CSS variable injection 
// CSS variable injection end 
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "inheritance-container" },
});
const __VLS_0 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_1 = __VLS_asFunctionalComponent(__VLS_0, new __VLS_0({
    header: "资产传承与过户执行预案",
    ...{ class: "inheritance-card" },
}));
const __VLS_2 = __VLS_1({
    header: "资产传承与过户执行预案",
    ...{ class: "inheritance-card" },
}, ...__VLS_functionalComponentArgsRest(__VLS_1));
__VLS_3.slots.default;
const __VLS_4 = {}.ElAlert;
/** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
// @ts-ignore
const __VLS_5 = __VLS_asFunctionalComponent(__VLS_4, new __VLS_4({
    title: "核心原则：生前规划，避免身后与失能混乱",
    type: "warning",
    description: "所有安排必须以符合《民法典》等法律法规为最高前提。请立即执行本页面的所有关键行动项。",
    showIcon: true,
    closable: (false),
    ...{ style: {} },
}));
const __VLS_6 = __VLS_5({
    title: "核心原则：生前规划，避免身后与失能混乱",
    type: "warning",
    description: "所有安排必须以符合《民法典》等法律法规为最高前提。请立即执行本页面的所有关键行动项。",
    showIcon: true,
    closable: (false),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_5));
const __VLS_8 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_9 = __VLS_asFunctionalComponent(__VLS_8, new __VLS_8({
    header: "关键法律工具与设置",
    ...{ class: "legal-tools" },
}));
const __VLS_10 = __VLS_9({
    header: "关键法律工具与设置",
    ...{ class: "legal-tools" },
}, ...__VLS_functionalComponentArgsRest(__VLS_9));
__VLS_11.slots.default;
const __VLS_12 = {}.ElTable;
/** @type {[typeof __VLS_components.ElTable, typeof __VLS_components.elTable, typeof __VLS_components.ElTable, typeof __VLS_components.elTable, ]} */ ;
// @ts-ignore
const __VLS_13 = __VLS_asFunctionalComponent(__VLS_12, new __VLS_12({
    data: (__VLS_ctx.legalTools),
    ...{ style: {} },
}));
const __VLS_14 = __VLS_13({
    data: (__VLS_ctx.legalTools),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_13));
__VLS_15.slots.default;
const __VLS_16 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_17 = __VLS_asFunctionalComponent(__VLS_16, new __VLS_16({
    prop: "tool",
    label: "法律工具",
    width: "150",
}));
const __VLS_18 = __VLS_17({
    prop: "tool",
    label: "法律工具",
    width: "150",
}, ...__VLS_functionalComponentArgsRest(__VLS_17));
const __VLS_20 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_21 = __VLS_asFunctionalComponent(__VLS_20, new __VLS_20({
    prop: "purpose",
    label: "功能与目的",
}));
const __VLS_22 = __VLS_21({
    prop: "purpose",
    label: "功能与目的",
}, ...__VLS_functionalComponentArgsRest(__VLS_21));
const __VLS_24 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_25 = __VLS_asFunctionalComponent(__VLS_24, new __VLS_24({
    prop: "status",
    label: "配置状态",
    width: "100",
}));
const __VLS_26 = __VLS_25({
    prop: "status",
    label: "配置状态",
    width: "100",
}, ...__VLS_functionalComponentArgsRest(__VLS_25));
__VLS_27.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_27.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_28 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_29 = __VLS_asFunctionalComponent(__VLS_28, new __VLS_28({
        type: (__VLS_ctx.getStatusTagType(row.status)),
        size: "small",
    }));
    const __VLS_30 = __VLS_29({
        type: (__VLS_ctx.getStatusTagType(row.status)),
        size: "small",
    }, ...__VLS_functionalComponentArgsRest(__VLS_29));
    __VLS_31.slots.default;
    (row.status);
    var __VLS_31;
}
var __VLS_27;
const __VLS_32 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_33 = __VLS_asFunctionalComponent(__VLS_32, new __VLS_32({
    prop: "deadline",
    label: "完成期限",
    width: "120",
}));
const __VLS_34 = __VLS_33({
    prop: "deadline",
    label: "完成期限",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_33));
const __VLS_36 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_37 = __VLS_asFunctionalComponent(__VLS_36, new __VLS_36({
    label: "操作",
    width: "150",
}));
const __VLS_38 = __VLS_37({
    label: "操作",
    width: "150",
}, ...__VLS_functionalComponentArgsRest(__VLS_37));
__VLS_39.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_39.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_40 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_41 = __VLS_asFunctionalComponent(__VLS_40, new __VLS_40({
        ...{ 'onClick': {} },
        size: "small",
        type: (row.status === '未完成' ? 'primary' : 'success'),
    }));
    const __VLS_42 = __VLS_41({
        ...{ 'onClick': {} },
        size: "small",
        type: (row.status === '未完成' ? 'primary' : 'success'),
    }, ...__VLS_functionalComponentArgsRest(__VLS_41));
    let __VLS_44;
    let __VLS_45;
    let __VLS_46;
    const __VLS_47 = {
        onClick: (...[$event]) => {
            __VLS_ctx.configureTool(row);
        }
    };
    __VLS_43.slots.default;
    (row.status === '未完成' ? '立即配置' : '查看详情');
    var __VLS_43;
}
var __VLS_39;
var __VLS_15;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "tool-reminder" },
    ...{ style: {} },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
var __VLS_11;
const __VLS_48 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_49 = __VLS_asFunctionalComponent(__VLS_48, new __VLS_48({
    header: "证券账户指定交易配置",
    ...{ class: "account-designation" },
    ...{ style: {} },
}));
const __VLS_50 = __VLS_49({
    header: "证券账户指定交易配置",
    ...{ class: "account-designation" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_49));
__VLS_51.slots.default;
const __VLS_52 = {}.ElAlert;
/** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
// @ts-ignore
const __VLS_53 = __VLS_asFunctionalComponent(__VLS_52, new __VLS_52({
    title: "这是最核心、最快捷的资产传承步骤",
    type: "info",
    description: "通过券商提供的指定交易功能，确保资产在身后无需通过复杂的遗产认证程序，直接过户给指定受益人。",
    showIcon: true,
    closable: (false),
}));
const __VLS_54 = __VLS_53({
    title: "这是最核心、最快捷的资产传承步骤",
    type: "info",
    description: "通过券商提供的指定交易功能，确保资产在身后无需通过复杂的遗产认证程序，直接过户给指定受益人。",
    showIcon: true,
    closable: (false),
}, ...__VLS_functionalComponentArgsRest(__VLS_53));
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "designation-content" },
    ...{ style: {} },
});
const __VLS_56 = {}.ElForm;
/** @type {[typeof __VLS_components.ElForm, typeof __VLS_components.elForm, typeof __VLS_components.ElForm, typeof __VLS_components.elForm, ]} */ ;
// @ts-ignore
const __VLS_57 = __VLS_asFunctionalComponent(__VLS_56, new __VLS_56({
    model: (__VLS_ctx.accountDesignation),
    labelWidth: "120px",
}));
const __VLS_58 = __VLS_57({
    model: (__VLS_ctx.accountDesignation),
    labelWidth: "120px",
}, ...__VLS_functionalComponentArgsRest(__VLS_57));
__VLS_59.slots.default;
const __VLS_60 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_61 = __VLS_asFunctionalComponent(__VLS_60, new __VLS_60({
    label: "券商名称",
}));
const __VLS_62 = __VLS_61({
    label: "券商名称",
}, ...__VLS_functionalComponentArgsRest(__VLS_61));
__VLS_63.slots.default;
const __VLS_64 = {}.ElInput;
/** @type {[typeof __VLS_components.ElInput, typeof __VLS_components.elInput, ]} */ ;
// @ts-ignore
const __VLS_65 = __VLS_asFunctionalComponent(__VLS_64, new __VLS_64({
    modelValue: (__VLS_ctx.accountDesignation.broker),
    placeholder: "请输入券商名称",
}));
const __VLS_66 = __VLS_65({
    modelValue: (__VLS_ctx.accountDesignation.broker),
    placeholder: "请输入券商名称",
}, ...__VLS_functionalComponentArgsRest(__VLS_65));
var __VLS_63;
const __VLS_68 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_69 = __VLS_asFunctionalComponent(__VLS_68, new __VLS_68({
    label: "证券账户",
}));
const __VLS_70 = __VLS_69({
    label: "证券账户",
}, ...__VLS_functionalComponentArgsRest(__VLS_69));
__VLS_71.slots.default;
const __VLS_72 = {}.ElInput;
/** @type {[typeof __VLS_components.ElInput, typeof __VLS_components.elInput, ]} */ ;
// @ts-ignore
const __VLS_73 = __VLS_asFunctionalComponent(__VLS_72, new __VLS_72({
    modelValue: (__VLS_ctx.accountDesignation.account),
    placeholder: "请输入证券账户号码",
}));
const __VLS_74 = __VLS_73({
    modelValue: (__VLS_ctx.accountDesignation.account),
    placeholder: "请输入证券账户号码",
}, ...__VLS_functionalComponentArgsRest(__VLS_73));
var __VLS_71;
const __VLS_76 = {}.ElFormItem;
/** @type {[typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, typeof __VLS_components.ElFormItem, typeof __VLS_components.elFormItem, ]} */ ;
// @ts-ignore
const __VLS_77 = __VLS_asFunctionalComponent(__VLS_76, new __VLS_76({
    label: "指定交易功能",
}));
const __VLS_78 = __VLS_77({
    label: "指定交易功能",
}, ...__VLS_functionalComponentArgsRest(__VLS_77));
__VLS_79.slots.default;
const __VLS_80 = {}.ElRadioGroup;
/** @type {[typeof __VLS_components.ElRadioGroup, typeof __VLS_components.elRadioGroup, typeof __VLS_components.ElRadioGroup, typeof __VLS_components.elRadioGroup, ]} */ ;
// @ts-ignore
const __VLS_81 = __VLS_asFunctionalComponent(__VLS_80, new __VLS_80({
    modelValue: (__VLS_ctx.accountDesignation.designationAvailable),
}));
const __VLS_82 = __VLS_81({
    modelValue: (__VLS_ctx.accountDesignation.designationAvailable),
}, ...__VLS_functionalComponentArgsRest(__VLS_81));
__VLS_83.slots.default;
const __VLS_84 = {}.ElRadio;
/** @type {[typeof __VLS_components.ElRadio, typeof __VLS_components.elRadio, typeof __VLS_components.ElRadio, typeof __VLS_components.elRadio, ]} */ ;
// @ts-ignore
const __VLS_85 = __VLS_asFunctionalComponent(__VLS_84, new __VLS_84({
    value: "available",
}));
const __VLS_86 = __VLS_85({
    value: "available",
}, ...__VLS_functionalComponentArgsRest(__VLS_85));
__VLS_87.slots.default;
var __VLS_87;
const __VLS_88 = {}.ElRadio;
/** @type {[typeof __VLS_components.ElRadio, typeof __VLS_components.elRadio, typeof __VLS_components.ElRadio, typeof __VLS_components.elRadio, ]} */ ;
// @ts-ignore
const __VLS_89 = __VLS_asFunctionalComponent(__VLS_88, new __VLS_88({
    value: "unavailable",
}));
const __VLS_90 = __VLS_89({
    value: "unavailable",
}, ...__VLS_functionalComponentArgsRest(__VLS_89));
__VLS_91.slots.default;
var __VLS_91;
const __VLS_92 = {}.ElRadio;
/** @type {[typeof __VLS_components.ElRadio, typeof __VLS_components.elRadio, typeof __VLS_components.ElRadio, typeof __VLS_components.elRadio, ]} */ ;
// @ts-ignore
const __VLS_93 = __VLS_asFunctionalComponent(__VLS_92, new __VLS_92({
    value: "unknown",
}));
const __VLS_94 = __VLS_93({
    value: "unknown",
}, ...__VLS_functionalComponentArgsRest(__VLS_93));
__VLS_95.slots.default;
var __VLS_95;
var __VLS_83;
var __VLS_79;
if (__VLS_ctx.accountDesignation.designationAvailable === 'available') {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ style: {} },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
    const __VLS_96 = {}.ElTable;
    /** @type {[typeof __VLS_components.ElTable, typeof __VLS_components.elTable, typeof __VLS_components.ElTable, typeof __VLS_components.elTable, ]} */ ;
    // @ts-ignore
    const __VLS_97 = __VLS_asFunctionalComponent(__VLS_96, new __VLS_96({
        data: (__VLS_ctx.beneficiaries),
        ...{ style: {} },
    }));
    const __VLS_98 = __VLS_97({
        data: (__VLS_ctx.beneficiaries),
        ...{ style: {} },
    }, ...__VLS_functionalComponentArgsRest(__VLS_97));
    __VLS_99.slots.default;
    const __VLS_100 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_101 = __VLS_asFunctionalComponent(__VLS_100, new __VLS_100({
        prop: "name",
        label: "受益人姓名",
    }));
    const __VLS_102 = __VLS_101({
        prop: "name",
        label: "受益人姓名",
    }, ...__VLS_functionalComponentArgsRest(__VLS_101));
    const __VLS_104 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_105 = __VLS_asFunctionalComponent(__VLS_104, new __VLS_104({
        prop: "relationship",
        label: "关系",
    }));
    const __VLS_106 = __VLS_105({
        prop: "relationship",
        label: "关系",
    }, ...__VLS_functionalComponentArgsRest(__VLS_105));
    const __VLS_108 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_109 = __VLS_asFunctionalComponent(__VLS_108, new __VLS_108({
        prop: "idCard",
        label: "身份证号",
    }));
    const __VLS_110 = __VLS_109({
        prop: "idCard",
        label: "身份证号",
    }, ...__VLS_functionalComponentArgsRest(__VLS_109));
    const __VLS_112 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_113 = __VLS_asFunctionalComponent(__VLS_112, new __VLS_112({
        prop: "percentage",
        label: "分配比例",
    }));
    const __VLS_114 = __VLS_113({
        prop: "percentage",
        label: "分配比例",
    }, ...__VLS_functionalComponentArgsRest(__VLS_113));
    const __VLS_116 = {}.ElTableColumn;
    /** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
    // @ts-ignore
    const __VLS_117 = __VLS_asFunctionalComponent(__VLS_116, new __VLS_116({
        label: "操作",
        width: "100",
    }));
    const __VLS_118 = __VLS_117({
        label: "操作",
        width: "100",
    }, ...__VLS_functionalComponentArgsRest(__VLS_117));
    __VLS_119.slots.default;
    {
        const { default: __VLS_thisSlot } = __VLS_119.slots;
        const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
        const __VLS_120 = {}.ElButton;
        /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
        // @ts-ignore
        const __VLS_121 = __VLS_asFunctionalComponent(__VLS_120, new __VLS_120({
            ...{ 'onClick': {} },
            size: "small",
        }));
        const __VLS_122 = __VLS_121({
            ...{ 'onClick': {} },
            size: "small",
        }, ...__VLS_functionalComponentArgsRest(__VLS_121));
        let __VLS_124;
        let __VLS_125;
        let __VLS_126;
        const __VLS_127 = {
            onClick: (...[$event]) => {
                if (!(__VLS_ctx.accountDesignation.designationAvailable === 'available'))
                    return;
                __VLS_ctx.editBeneficiary(row);
            }
        };
        __VLS_123.slots.default;
        var __VLS_123;
    }
    var __VLS_119;
    var __VLS_99;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ style: {} },
    });
    const __VLS_128 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_129 = __VLS_asFunctionalComponent(__VLS_128, new __VLS_128({
        ...{ 'onClick': {} },
        type: "primary",
    }));
    const __VLS_130 = __VLS_129({
        ...{ 'onClick': {} },
        type: "primary",
    }, ...__VLS_functionalComponentArgsRest(__VLS_129));
    let __VLS_132;
    let __VLS_133;
    let __VLS_134;
    const __VLS_135 = {
        onClick: (__VLS_ctx.addBeneficiary)
    };
    __VLS_131.slots.default;
    var __VLS_131;
    const __VLS_136 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_137 = __VLS_asFunctionalComponent(__VLS_136, new __VLS_136({
        ...{ 'onClick': {} },
    }));
    const __VLS_138 = __VLS_137({
        ...{ 'onClick': {} },
    }, ...__VLS_functionalComponentArgsRest(__VLS_137));
    let __VLS_140;
    let __VLS_141;
    let __VLS_142;
    const __VLS_143 = {
        onClick: (__VLS_ctx.saveDesignation)
    };
    __VLS_139.slots.default;
    var __VLS_139;
}
else if (__VLS_ctx.accountDesignation.designationAvailable === 'unavailable') {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ style: {} },
    });
    const __VLS_144 = {}.ElAlert;
    /** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
    // @ts-ignore
    const __VLS_145 = __VLS_asFunctionalComponent(__VLS_144, new __VLS_144({
        title: "指定交易功能不可用",
        type: "error",
        description: "请立即联系券商客服核实，或考虑更换支持指定交易功能的券商。",
        showIcon: true,
    }));
    const __VLS_146 = __VLS_145({
        title: "指定交易功能不可用",
        type: "error",
        description: "请立即联系券商客服核实，或考虑更换支持指定交易功能的券商。",
        showIcon: true,
    }, ...__VLS_functionalComponentArgsRest(__VLS_145));
}
var __VLS_59;
var __VLS_51;
const __VLS_148 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_149 = __VLS_asFunctionalComponent(__VLS_148, new __VLS_148({
    header: "传承执行流程",
    ...{ class: "execution-flow" },
    ...{ style: {} },
}));
const __VLS_150 = __VLS_149({
    header: "传承执行流程",
    ...{ class: "execution-flow" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_149));
__VLS_151.slots.default;
const __VLS_152 = {}.ElSteps;
/** @type {[typeof __VLS_components.ElSteps, typeof __VLS_components.elSteps, typeof __VLS_components.ElSteps, typeof __VLS_components.elSteps, ]} */ ;
// @ts-ignore
const __VLS_153 = __VLS_asFunctionalComponent(__VLS_152, new __VLS_152({
    active: (__VLS_ctx.executionFlowStep),
    alignCenter: true,
}));
const __VLS_154 = __VLS_153({
    active: (__VLS_ctx.executionFlowStep),
    alignCenter: true,
}, ...__VLS_functionalComponentArgsRest(__VLS_153));
__VLS_155.slots.default;
const __VLS_156 = {}.ElStep;
/** @type {[typeof __VLS_components.ElStep, typeof __VLS_components.elStep, ]} */ ;
// @ts-ignore
const __VLS_157 = __VLS_asFunctionalComponent(__VLS_156, new __VLS_156({
    title: "事件发生",
    description: "失能或身后事件确认",
}));
const __VLS_158 = __VLS_157({
    title: "事件发生",
    description: "失能或身后事件确认",
}, ...__VLS_functionalComponentArgsRest(__VLS_157));
const __VLS_160 = {}.ElStep;
/** @type {[typeof __VLS_components.ElStep, typeof __VLS_components.elStep, ]} */ ;
// @ts-ignore
const __VLS_161 = __VLS_asFunctionalComponent(__VLS_160, new __VLS_160({
    title: "资产过户",
    description: "凭法律文件办理过户",
}));
const __VLS_162 = __VLS_161({
    title: "资产过户",
    description: "凭法律文件办理过户",
}, ...__VLS_functionalComponentArgsRest(__VLS_161));
const __VLS_164 = {}.ElStep;
/** @type {[typeof __VLS_components.ElStep, typeof __VLS_components.elStep, ]} */ ;
// @ts-ignore
const __VLS_165 = __VLS_asFunctionalComponent(__VLS_164, new __VLS_164({
    title: "投资管理继承",
    description: "继承人接管投资管理",
}));
const __VLS_166 = __VLS_165({
    title: "投资管理继承",
    description: "继承人接管投资管理",
}, ...__VLS_functionalComponentArgsRest(__VLS_165));
const __VLS_168 = {}.ElStep;
/** @type {[typeof __VLS_components.ElStep, typeof __VLS_components.elStep, ]} */ ;
// @ts-ignore
const __VLS_169 = __VLS_asFunctionalComponent(__VLS_168, new __VLS_168({
    title: "系统延续",
    description: "维持MAQuant系统运行",
}));
const __VLS_170 = __VLS_169({
    title: "系统延续",
    description: "维持MAQuant系统运行",
}, ...__VLS_functionalComponentArgsRest(__VLS_169));
var __VLS_155;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "flow-details" },
    ...{ style: {} },
});
if (__VLS_ctx.executionFlowStep === 1) {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
    const __VLS_172 = {}.ElRow;
    /** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
    // @ts-ignore
    const __VLS_173 = __VLS_asFunctionalComponent(__VLS_172, new __VLS_172({
        gutter: (20),
    }));
    const __VLS_174 = __VLS_173({
        gutter: (20),
    }, ...__VLS_functionalComponentArgsRest(__VLS_173));
    __VLS_175.slots.default;
    const __VLS_176 = {}.ElCol;
    /** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
    // @ts-ignore
    const __VLS_177 = __VLS_asFunctionalComponent(__VLS_176, new __VLS_176({
        span: (12),
    }));
    const __VLS_178 = __VLS_177({
        span: (12),
    }, ...__VLS_functionalComponentArgsRest(__VLS_177));
    __VLS_179.slots.default;
    const __VLS_180 = {}.ElCard;
    /** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
    // @ts-ignore
    const __VLS_181 = __VLS_asFunctionalComponent(__VLS_180, new __VLS_180({
        shadow: "hover",
    }));
    const __VLS_182 = __VLS_181({
        shadow: "hover",
    }, ...__VLS_functionalComponentArgsRest(__VLS_181));
    __VLS_183.slots.default;
    {
        const { header: __VLS_thisSlot } = __VLS_183.slots;
        __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
            ...{ style: {} },
        });
    }
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "flow-content" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.ul, __VLS_intrinsicElements.ul)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    var __VLS_183;
    var __VLS_179;
    const __VLS_184 = {}.ElCol;
    /** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
    // @ts-ignore
    const __VLS_185 = __VLS_asFunctionalComponent(__VLS_184, new __VLS_184({
        span: (12),
    }));
    const __VLS_186 = __VLS_185({
        span: (12),
    }, ...__VLS_functionalComponentArgsRest(__VLS_185));
    __VLS_187.slots.default;
    const __VLS_188 = {}.ElCard;
    /** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
    // @ts-ignore
    const __VLS_189 = __VLS_asFunctionalComponent(__VLS_188, new __VLS_188({
        shadow: "hover",
    }));
    const __VLS_190 = __VLS_189({
        shadow: "hover",
    }, ...__VLS_functionalComponentArgsRest(__VLS_189));
    __VLS_191.slots.default;
    {
        const { header: __VLS_thisSlot } = __VLS_191.slots;
        __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
            ...{ style: {} },
        });
    }
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "flow-content" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.ul, __VLS_intrinsicElements.ul)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    var __VLS_191;
    var __VLS_187;
    var __VLS_175;
}
if (__VLS_ctx.executionFlowStep === 2) {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
    const __VLS_192 = {}.ElAlert;
    /** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
    // @ts-ignore
    const __VLS_193 = __VLS_asFunctionalComponent(__VLS_192, new __VLS_192({
        title: "资产将依据指定交易设置直接、快速过户",
        type: "success",
        description: "无需通过复杂的遗产认证程序，大大简化流程。",
        showIcon: true,
    }));
    const __VLS_194 = __VLS_193({
        title: "资产将依据指定交易设置直接、快速过户",
        type: "success",
        description: "无需通过复杂的遗产认证程序，大大简化流程。",
        showIcon: true,
    }, ...__VLS_functionalComponentArgsRest(__VLS_193));
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ style: {} },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
}
if (__VLS_ctx.executionFlowStep === 3) {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "management-guidance" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.ol, __VLS_intrinsicElements.ol)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    const __VLS_196 = {}.ElAlert;
    /** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
    // @ts-ignore
    const __VLS_197 = __VLS_asFunctionalComponent(__VLS_196, new __VLS_196({
        title: "特别提醒",
        type: "warning",
        description: "在最初阶段，唯一要做的就是维持系统运行。继承人在完全理解系统后，再商议是否进行修订。",
        showIcon: true,
        ...{ style: {} },
    }));
    const __VLS_198 = __VLS_197({
        title: "特别提醒",
        type: "warning",
        description: "在最初阶段，唯一要做的就是维持系统运行。继承人在完全理解系统后，再商议是否进行修订。",
        showIcon: true,
        ...{ style: {} },
    }, ...__VLS_functionalComponentArgsRest(__VLS_197));
}
if (__VLS_ctx.executionFlowStep === 4) {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: "system-continuation" },
    });
    __VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.ul, __VLS_intrinsicElements.ul)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({});
    const __VLS_200 = {}.ElAlert;
    /** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
    // @ts-ignore
    const __VLS_201 = __VLS_asFunctionalComponent(__VLS_200, new __VLS_200({
        title: "系统失效预案",
        type: "info",
        description: "若系统长期无法使用，立即启用Excel备用方案，手动实现再平衡算法。",
        showIcon: true,
        ...{ style: {} },
    }));
    const __VLS_202 = __VLS_201({
        title: "系统失效预案",
        type: "info",
        description: "若系统长期无法使用，立即启用Excel备用方案，手动实现再平衡算法。",
        showIcon: true,
        ...{ style: {} },
    }, ...__VLS_functionalComponentArgsRest(__VLS_201));
}
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "flow-actions" },
    ...{ style: {} },
});
if (__VLS_ctx.executionFlowStep > 1) {
    const __VLS_204 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_205 = __VLS_asFunctionalComponent(__VLS_204, new __VLS_204({
        ...{ 'onClick': {} },
    }));
    const __VLS_206 = __VLS_205({
        ...{ 'onClick': {} },
    }, ...__VLS_functionalComponentArgsRest(__VLS_205));
    let __VLS_208;
    let __VLS_209;
    let __VLS_210;
    const __VLS_211 = {
        onClick: (...[$event]) => {
            if (!(__VLS_ctx.executionFlowStep > 1))
                return;
            __VLS_ctx.executionFlowStep--;
        }
    };
    __VLS_207.slots.default;
    var __VLS_207;
}
const __VLS_212 = {}.ElButton;
/** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
// @ts-ignore
const __VLS_213 = __VLS_asFunctionalComponent(__VLS_212, new __VLS_212({
    ...{ 'onClick': {} },
    type: "primary",
    disabled: (__VLS_ctx.executionFlowStep === 4),
}));
const __VLS_214 = __VLS_213({
    ...{ 'onClick': {} },
    type: "primary",
    disabled: (__VLS_ctx.executionFlowStep === 4),
}, ...__VLS_functionalComponentArgsRest(__VLS_213));
let __VLS_216;
let __VLS_217;
let __VLS_218;
const __VLS_219 = {
    onClick: (__VLS_ctx.nextFlowStep)
};
__VLS_215.slots.default;
(__VLS_ctx.executionFlowStep === 4 ? '流程完成' : '下一步');
var __VLS_215;
var __VLS_151;
const __VLS_220 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_221 = __VLS_asFunctionalComponent(__VLS_220, new __VLS_220({
    header: "必须避免的陷阱",
    ...{ class: "traps-avoidance" },
    ...{ style: {} },
}));
const __VLS_222 = __VLS_221({
    header: "必须避免的陷阱",
    ...{ class: "traps-avoidance" },
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_221));
__VLS_223.slots.default;
const __VLS_224 = {}.ElAlert;
/** @type {[typeof __VLS_components.ElAlert, typeof __VLS_components.elAlert, ]} */ ;
// @ts-ignore
const __VLS_225 = __VLS_asFunctionalComponent(__VLS_224, new __VLS_224({
    title: "以下行为将导致传承失败或产生法律风险",
    type: "error",
    description: "请严格遵守正确的传承规划方式。",
    showIcon: true,
    closable: (false),
}));
const __VLS_226 = __VLS_225({
    title: "以下行为将导致传承失败或产生法律风险",
    type: "error",
    description: "请严格遵守正确的传承规划方式。",
    showIcon: true,
    closable: (false),
}, ...__VLS_functionalComponentArgsRest(__VLS_225));
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "traps-list" },
    ...{ style: {} },
});
const __VLS_228 = {}.ElRow;
/** @type {[typeof __VLS_components.ElRow, typeof __VLS_components.elRow, typeof __VLS_components.ElRow, typeof __VLS_components.elRow, ]} */ ;
// @ts-ignore
const __VLS_229 = __VLS_asFunctionalComponent(__VLS_228, new __VLS_228({
    gutter: (20),
}));
const __VLS_230 = __VLS_229({
    gutter: (20),
}, ...__VLS_functionalComponentArgsRest(__VLS_229));
__VLS_231.slots.default;
const __VLS_232 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_233 = __VLS_asFunctionalComponent(__VLS_232, new __VLS_232({
    span: (8),
}));
const __VLS_234 = __VLS_233({
    span: (8),
}, ...__VLS_functionalComponentArgsRest(__VLS_233));
__VLS_235.slots.default;
const __VLS_236 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_237 = __VLS_asFunctionalComponent(__VLS_236, new __VLS_236({
    shadow: "hover",
    ...{ class: "trap-card" },
}));
const __VLS_238 = __VLS_237({
    shadow: "hover",
    ...{ class: "trap-card" },
}, ...__VLS_functionalComponentArgsRest(__VLS_237));
__VLS_239.slots.default;
{
    const { header: __VLS_thisSlot } = __VLS_239.slots;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ style: {} },
    });
}
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "trap-content" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
var __VLS_239;
var __VLS_235;
const __VLS_240 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_241 = __VLS_asFunctionalComponent(__VLS_240, new __VLS_240({
    span: (8),
}));
const __VLS_242 = __VLS_241({
    span: (8),
}, ...__VLS_functionalComponentArgsRest(__VLS_241));
__VLS_243.slots.default;
const __VLS_244 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_245 = __VLS_asFunctionalComponent(__VLS_244, new __VLS_244({
    shadow: "hover",
    ...{ class: "trap-card" },
}));
const __VLS_246 = __VLS_245({
    shadow: "hover",
    ...{ class: "trap-card" },
}, ...__VLS_functionalComponentArgsRest(__VLS_245));
__VLS_247.slots.default;
{
    const { header: __VLS_thisSlot } = __VLS_247.slots;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ style: {} },
    });
}
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "trap-content" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
var __VLS_247;
var __VLS_243;
const __VLS_248 = {}.ElCol;
/** @type {[typeof __VLS_components.ElCol, typeof __VLS_components.elCol, typeof __VLS_components.ElCol, typeof __VLS_components.elCol, ]} */ ;
// @ts-ignore
const __VLS_249 = __VLS_asFunctionalComponent(__VLS_248, new __VLS_248({
    span: (8),
}));
const __VLS_250 = __VLS_249({
    span: (8),
}, ...__VLS_functionalComponentArgsRest(__VLS_249));
__VLS_251.slots.default;
const __VLS_252 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_253 = __VLS_asFunctionalComponent(__VLS_252, new __VLS_252({
    shadow: "hover",
    ...{ class: "trap-card" },
}));
const __VLS_254 = __VLS_253({
    shadow: "hover",
    ...{ class: "trap-card" },
}, ...__VLS_functionalComponentArgsRest(__VLS_253));
__VLS_255.slots.default;
{
    const { header: __VLS_thisSlot } = __VLS_255.slots;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ style: {} },
    });
}
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "trap-content" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
var __VLS_255;
var __VLS_251;
var __VLS_231;
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "final-reminder" },
    ...{ style: {} },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.h4, __VLS_intrinsicElements.h4)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
const __VLS_256 = {}.ElCheckboxGroup;
/** @type {[typeof __VLS_components.ElCheckboxGroup, typeof __VLS_components.elCheckboxGroup, typeof __VLS_components.ElCheckboxGroup, typeof __VLS_components.elCheckboxGroup, ]} */ ;
// @ts-ignore
const __VLS_257 = __VLS_asFunctionalComponent(__VLS_256, new __VLS_256({
    modelValue: (__VLS_ctx.checklistItems),
}));
const __VLS_258 = __VLS_257({
    modelValue: (__VLS_ctx.checklistItems),
}, ...__VLS_functionalComponentArgsRest(__VLS_257));
__VLS_259.slots.default;
const __VLS_260 = {}.ElCheckbox;
/** @type {[typeof __VLS_components.ElCheckbox, typeof __VLS_components.elCheckbox, ]} */ ;
// @ts-ignore
const __VLS_261 = __VLS_asFunctionalComponent(__VLS_260, new __VLS_260({
    label: "证券账户指定交易配置完成",
    value: "designation",
}));
const __VLS_262 = __VLS_261({
    label: "证券账户指定交易配置完成",
    value: "designation",
}, ...__VLS_functionalComponentArgsRest(__VLS_261));
const __VLS_264 = {}.ElCheckbox;
/** @type {[typeof __VLS_components.ElCheckbox, typeof __VLS_components.elCheckbox, ]} */ ;
// @ts-ignore
const __VLS_265 = __VLS_asFunctionalComponent(__VLS_264, new __VLS_264({
    label: "遗嘱正式起草并公证",
    value: "will",
}));
const __VLS_266 = __VLS_265({
    label: "遗嘱正式起草并公证",
    value: "will",
}, ...__VLS_functionalComponentArgsRest(__VLS_265));
const __VLS_268 = {}.ElCheckbox;
/** @type {[typeof __VLS_components.ElCheckbox, typeof __VLS_components.elCheckbox, ]} */ ;
// @ts-ignore
const __VLS_269 = __VLS_asFunctionalComponent(__VLS_268, new __VLS_268({
    label: "持久授权书签署完成",
    value: "powerOfAttorney",
}));
const __VLS_270 = __VLS_269({
    label: "持久授权书签署完成",
    value: "powerOfAttorney",
}, ...__VLS_functionalComponentArgsRest(__VLS_269));
const __VLS_272 = {}.ElCheckbox;
/** @type {[typeof __VLS_components.ElCheckbox, typeof __VLS_components.elCheckbox, ]} */ ;
// @ts-ignore
const __VLS_273 = __VLS_asFunctionalComponent(__VLS_272, new __VLS_272({
    label: "《致家人操作指引》编写完成",
    value: "familyGuide",
}));
const __VLS_274 = __VLS_273({
    label: "《致家人操作指引》编写完成",
    value: "familyGuide",
}, ...__VLS_functionalComponentArgsRest(__VLS_273));
const __VLS_276 = {}.ElCheckbox;
/** @type {[typeof __VLS_components.ElCheckbox, typeof __VLS_components.elCheckbox, ]} */ ;
// @ts-ignore
const __VLS_277 = __VLS_asFunctionalComponent(__VLS_276, new __VLS_276({
    label: "所有法律文件妥善保管",
    value: "documentsSafe",
}));
const __VLS_278 = __VLS_277({
    label: "所有法律文件妥善保管",
    value: "documentsSafe",
}, ...__VLS_functionalComponentArgsRest(__VLS_277));
var __VLS_259;
var __VLS_223;
var __VLS_3;
/** @type {__VLS_StyleScopedClasses['inheritance-container']} */ ;
/** @type {__VLS_StyleScopedClasses['inheritance-card']} */ ;
/** @type {__VLS_StyleScopedClasses['legal-tools']} */ ;
/** @type {__VLS_StyleScopedClasses['tool-reminder']} */ ;
/** @type {__VLS_StyleScopedClasses['account-designation']} */ ;
/** @type {__VLS_StyleScopedClasses['designation-content']} */ ;
/** @type {__VLS_StyleScopedClasses['execution-flow']} */ ;
/** @type {__VLS_StyleScopedClasses['flow-details']} */ ;
/** @type {__VLS_StyleScopedClasses['flow-content']} */ ;
/** @type {__VLS_StyleScopedClasses['flow-content']} */ ;
/** @type {__VLS_StyleScopedClasses['management-guidance']} */ ;
/** @type {__VLS_StyleScopedClasses['system-continuation']} */ ;
/** @type {__VLS_StyleScopedClasses['flow-actions']} */ ;
/** @type {__VLS_StyleScopedClasses['traps-avoidance']} */ ;
/** @type {__VLS_StyleScopedClasses['traps-list']} */ ;
/** @type {__VLS_StyleScopedClasses['trap-card']} */ ;
/** @type {__VLS_StyleScopedClasses['trap-content']} */ ;
/** @type {__VLS_StyleScopedClasses['trap-card']} */ ;
/** @type {__VLS_StyleScopedClasses['trap-content']} */ ;
/** @type {__VLS_StyleScopedClasses['trap-card']} */ ;
/** @type {__VLS_StyleScopedClasses['trap-content']} */ ;
/** @type {__VLS_StyleScopedClasses['final-reminder']} */ ;
var __VLS_dollars;
const __VLS_self = (await import('vue')).defineComponent({
    setup() {
        return {
            legalTools: legalTools,
            accountDesignation: accountDesignation,
            beneficiaries: beneficiaries,
            executionFlowStep: executionFlowStep,
            checklistItems: checklistItems,
            getStatusTagType: getStatusTagType,
            configureTool: configureTool,
            addBeneficiary: addBeneficiary,
            editBeneficiary: editBeneficiary,
            saveDesignation: saveDesignation,
            nextFlowStep: nextFlowStep,
        };
    },
});
export default (await import('vue')).defineComponent({
    setup() {
        return {};
    },
});
; /* PartiallyEnd: #4569/main.vue */
