/**
 * 订单类型定义
 * @module types/order
 */

/**
 * 订单条目
 * @typedef {Object} OrderItem
 * @property {string} productName - 商品名称
 * @property {number} quantity - 数量
 * @property {number} price - 单价
 */

/**
 * 订单状态枚举
 * @typedef {'pending'|'processing'|'shipped'|'completed'|'cancelled'} OrderStatus
 */

/**
 * 支付方式枚举
 * @typedef {'wechat'|'alipay'|'card'} PaymentMethod
 */

/**
 * 订单实体
 * @typedef {Object} Order
 * @property {number} id - 订单ID
 * @property {string} orderNo - 订单编号
 * @property {string} customerName - 客户姓名
 * @property {string} phone - 手机号
 * @property {number} totalAmount - 总金额
 * @property {OrderStatus} status - 订单状态
 * @property {PaymentMethod} paymentMethod - 支付方式
 * @property {OrderItem[]} items - 订单明细
 * @property {string} remark - 备注
 * @property {string} deliveryAddress - 收货地址
 * @property {string} createdAt - 创建时间
 */

/**
 * 创建/编辑订单表单
 * @typedef {Object} OrderForm
 * @property {string} customerName - 客户姓名
 * @property {string} phone - 手机号
 * @property {PaymentMethod} paymentMethod - 支付方式
 * @property {OrderItem[]} items - 订单明细
 * @property {string} [remark] - 备注
 * @property {string} [deliveryAddress] - 收货地址
 */

export default {}