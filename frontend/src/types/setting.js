/**
 * 系统设置类型定义
 * @module types/setting
 */

/**
 * 系统设置实体
 * @typedef {Object} SystemSettings
 * @property {string} siteName - 站点名称
 * @property {string} logo - Logo URL
 * @property {string} contactPhone - 联系电话
 * @property {string} contactEmail - 联系邮箱
 * @property {number} orderAutoConfirmHours - 订单自动确认小时数
 * @property {boolean} lowStockAlert - 低库存预警开关
 * @property {number} lowStockThreshold - 低库存阈值
 * @property {boolean} smsNotify - 短信通知开关
 * @property {boolean} emailNotify - 邮件通知开关
 * @property {boolean} maintenanceMode - 维护模式
 */

/**
 * 更新设置表单
 * @typedef {Object} SettingsForm
 * @property {string} [siteName] - 站点名称
 * @property {string} [logo] - Logo URL
 * @property {string} [contactPhone] - 联系电话
 * @property {string} [contactEmail] - 联系邮箱
 * @property {number} [orderAutoConfirmHours] - 订单自动确认小时数
 * @property {boolean} [lowStockAlert] - 低库存预警开关
 * @property {number} [lowStockThreshold] - 低库存阈值
 * @property {boolean} [smsNotify] - 短信通知开关
 * @property {boolean} [emailNotify] - 邮件通知开关
 * @property {boolean} [maintenanceMode] - 维护模式
 */

export default {}