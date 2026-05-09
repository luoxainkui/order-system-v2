/**
 * 客户类型定义
 * @module types/customer
 */

/**
 * 客户实体
 * @typedef {Object} Customer
 * @property {number} id - 客户ID
 * @property {string} name - 客户姓名
 * @property {string} phone - 手机号
 * @property {string} email - 邮箱
 * @property {string} company - 公司名称
 * @property {number} totalOrders - 累计订单数
 * @property {number} totalAmount - 累计消费金额
 * @property {string} createdAt - 创建时间
 * @property {string} address - 地址
 */

/**
 * 创建/编辑客户表单
 * @typedef {Object} CustomerForm
 * @property {string} name - 客户姓名
 * @property {string} phone - 手机号
 * @property {string} [email] - 邮箱
 * @property {string} [company] - 公司名称
 * @property {string} [address] - 地址
 */

export default {}