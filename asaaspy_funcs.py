"""مولّد تلقائياً — مكتبة asaaspy لـ APL.

مكتبة asaaspy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asaaspy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASAASPY_FUNCS = {
    "اساسبي_ستشيماس_أساس_أساس_ستشيما": "asaaspy.schemas.base.BaseSchema",
    "اساسبي_ستشيماس_أساس_أساس_ستشيما_اس_لين_قاموس": "asaaspy.schemas.base.BaseSchema.as_lean_dict",
    "اساسبي_ستشيماس_أساس_باجيناتيد_عرض_ستشيما": "asaaspy.schemas.base.PaginatedViewSchema",
    "اساسبي_ستشيماس_أساس_باجيناتيد_كويري_بارامس": "asaaspy.schemas.base.PaginatedQueryParams",
    "اساسبي_ستشيماس_أساس_سانيتيز_إلى_جسون": "asaaspy.schemas.base.sanitize_to_json",
    "اساسبي_ستشيماس_أساس_عرض_عنصر_ستشيما": "asaaspy.schemas.base.ViewItemSchema",
    "اساسبي_ستشيماس_ف_3_بانك_اكاونت_ستاتوس_عرض_ستشيما": "asaaspy.schemas.v3.bank.AccountStatusViewSchema",
    "اساسبي_ستشيماس_ف_3_بانك_بانك_اكاونت_عرض_ستشيما": "asaaspy.schemas.v3.bank.BankAccountViewSchema",
    "اساسبي_ستشيماس_ف_3_بانك_بانك_بالانك_عرض_ستشيما": "asaaspy.schemas.v3.bank.BankBalanceViewSchema",
    "اساسبي_ستشيماس_ف_3_بانك_ترانساكتيون_عنصر_عرض_ستشيما": "asaaspy.schemas.v3.bank.TransactionItemViewSchema",
    "اساسبي_ستشيماس_ف_3_بانك_ستاتوس_ينوم": "asaaspy.schemas.v3.bank.StatusEnum",
    "اساسبي_ستشيماس_ف_3_بيكس_QR_كود_بي_عرض_ستشيما": "asaaspy.schemas.v3.pix.QRCodePayViewSchema",
    "اساسبي_ستشيماس_ف_3_بيكس_QR_كود_بي_يكستيرنال_اكاونت_عرض_ستشيما": "asaaspy.schemas.v3.pix.QRCodePayExternalAccountViewSchema",
    "اساسبي_ستشيماس_ف_3_بيكس_QR_كود_بير_عرض_ستشيما": "asaaspy.schemas.v3.pix.QRCodePayerViewSchema",
    "اساسبي_ستشيماس_ف_3_بيكس_QR_كود_بيلود_ستشيما": "asaaspy.schemas.v3.pix.QRCodePayloadSchema",
    "اساسبي_ستشيماس_ف_3_بيكس_QR_كود_عرض_ستشيما": "asaaspy.schemas.v3.pix.QRCodeViewSchema",
    "اساسبي_ستشيماس_ف_3_بيكس_QR_كود_معلومات_عرض_ستشيما": "asaaspy.schemas.v3.pix.QRCodeInfoViewSchema",
    "اساسبي_ستشيماس_ف_3_بيكس_بيكس_ترانساكتيون_ستشيما": "asaaspy.schemas.v3.pix.PixTransactionSchema",
    "اساسبي_ستشيماس_ف_3_بيكس_بيكس_ترانساكتيونس_صفّي_حسب_ستشيما": "asaaspy.schemas.v3.pix.PixTransactionsFilterBySchema",
    "اساسبي_ستشيماس_ف_3_بيكس_بيكس_مفتاح_صفّي_حسب": "asaaspy.schemas.v3.pix.PixKeyFilterBy",
    "اساسبي_ستشيماس_ف_3_بيكس_بيكس_مفتاح_عرض_ستشيما": "asaaspy.schemas.v3.pix.PixKeyViewSchema",
    "اساسبي_ستشيماس_ف_3_بيكس_بيكس_وريجينال_ترانساكتيون_عرض_ستشيما": "asaaspy.schemas.v3.pix.PixOriginalTransactionViewSchema",
    "اساسبي_ستشيماس_ف_3_بيكس_ستاتيك_QR_كود_ستشيما": "asaaspy.schemas.v3.pix.StaticQRCodeSchema",
    "اساسبي_ستشيماس_ف_3_بيكس_ستاتيك_QR_كود_عرض_ستشيما": "asaaspy.schemas.v3.pix.StaticQRCodeViewSchema",
    "اساسبي_ستشيماس_ف_3_بيمينت_بيلينج_نوع": "asaaspy.schemas.v3.payment.BillingType",
    "اساسبي_ستشيماس_ف_3_بيمينت_بيمينت_إنشاء_ستشيما": "asaaspy.schemas.v3.payment.PaymentCreateSchema",
    "اساسبي_ستشيماس_ف_3_بيمينت_بيمينت_صفّي_حسب": "asaaspy.schemas.v3.payment.PaymentFilterBy",
    "اساسبي_ستشيماس_ف_3_بيمينت_بيمينت_عرض_ستشيما": "asaaspy.schemas.v3.payment.PaymentViewSchema",
    "اساسبي_ستشيماس_ف_3_بيمينت_ديسكاونت_ديتيل": "asaaspy.schemas.v3.payment.DiscountDetail",
    "اساسبي_ستشيماس_ف_3_بيمينت_رد_نداء_ديتيل": "asaaspy.schemas.v3.payment.CallbackDetail",
    "اساسبي_ستشيماس_ف_3_بيمينت_ريفوند_ديتيل": "asaaspy.schemas.v3.payment.RefundDetail",
    "اساسبي_ستشيماس_ف_3_بيمينت_فين_ديتيل": "asaaspy.schemas.v3.payment.FineDetail",
    "اساسبي_ستشيماس_ف_3_بيمينت_قسّم_ديتيل": "asaaspy.schemas.v3.payment.SplitDetail",
    "اساسبي_ستشيماس_ف_3_بيمينت_ينتيريست_ديتيل": "asaaspy.schemas.v3.payment.InterestDetail",
    "اساسبي_ستشيماس_ف_3_ترانسفير_بانك_اكاونت_TED_ستشيما": "asaaspy.schemas.v3.transfer.BankAccountTEDSchema",
    "اساسبي_ستشيماس_ف_3_ترانسفير_بانك_اكاونت_عرض_ستشيما": "asaaspy.schemas.v3.transfer.BankAccountViewSchema",
    "اساسبي_ستشيماس_ف_3_ترانسفير_بانك_ديتيل_عرض_ستشيما": "asaaspy.schemas.v3.transfer.BankDetailViewSchema",
    "اساسبي_ستشيماس_ف_3_ترانسفير_بانك_ستشيما": "asaaspy.schemas.v3.transfer.BankSchema",
    "اساسبي_ستشيماس_ف_3_ترانسفير_ترانسفير_ستشيما": "asaaspy.schemas.v3.transfer.TransferSchema",
    "اساسبي_ستشيماس_ف_3_ترانسفير_ترانسفير_صفّي_حسب": "asaaspy.schemas.v3.transfer.TransferFilterBy",
    "اساسبي_ستشيماس_ف_3_ترانسفير_ترانسفير_عنصر_عرض_ستشيما": "asaaspy.schemas.v3.transfer.TransferItemViewSchema",
    "اساسبي_ستشيماس_ف_3_سوباكاونت_سوب_اكاونت_بانك_اكاونت_عرض_ستشيما": "asaaspy.schemas.v3.subaccount.SubAccountBankAccountViewSchema",
    "اساسبي_ستشيماس_ف_3_سوباكاونت_سوب_اكاونت_ستشيما": "asaaspy.schemas.v3.subaccount.SubAccountSchema",
    "اساسبي_ستشيماس_ف_3_سوباكاونت_سوب_اكاونت_صفّي_حسب_ستشيما": "asaaspy.schemas.v3.subaccount.SubAccountFilterBySchema",
    "اساسبي_ستشيماس_ف_3_سوباكاونت_سوب_اكاونت_عرض_ستشيما": "asaaspy.schemas.v3.subaccount.SubAccountViewSchema",
    "اساسبي_ستشيماس_ف_3_سوباكاونت_سوب_اكاونت_كوميرسيال_معلومات_يكسبيراتيون_عرض_ستشيما": "asaaspy.schemas.v3.subaccount.SubAccountCommercialInfoExpirationViewSchema",
    "اساسبي_ستشيماس_ف_3_سوباكاونت_ويبهوك_ستشيما": "asaaspy.schemas.v3.subaccount.WebhookSchema",
    "اساسبي_ستشيماس_ف_3_كوستومير_كوستومير_ستشيما": "asaaspy.schemas.v3.customer.CustomerSchema",
    "اساسبي_ستشيماس_ف_3_كوستومير_كوستومير_سيرتش_بارامس": "asaaspy.schemas.v3.customer.CustomerSearchParams",
    "اساسبي_ستشيماس_ف_3_كوستومير_كوستومير_عرض_ستشيما": "asaaspy.schemas.v3.customer.CustomerViewSchema",
    "اساسبي_ستشيماس_ف_3_مي_اكاونت_اكاونت_دوكومينت": "asaaspy.schemas.v3.my_account.AccountDocument",
    "اساسبي_ستشيماس_ف_3_مي_اكاونت_اكاونت_دوكومينت_ديتيل": "asaaspy.schemas.v3.my_account.AccountDocumentDetail",
    "اساسبي_ستشيماس_ف_3_مي_اكاونت_ريسبونسيبل_ستشيما": "asaaspy.schemas.v3.my_account.ResponsibleSchema",
    "اساسبي_ستشيماس_ف_3_مي_اكاونت_مي_اكاونت_أغلق_عرض_ستشيما": "asaaspy.schemas.v3.my_account.MyAccountCloseViewSchema",
    "اساسبي_ستشيماس_ف_3_مي_اكاونت_مي_اكاونت_دوكومينتس_عرض_ستشيما": "asaaspy.schemas.v3.my_account.MyAccountDocumentsViewSchema",
    "اساسبي_ستشيماس_ف_3_مي_اكاونت_مي_اكاونت_ستاتوس_عرض_ستشيما": "asaaspy.schemas.v3.my_account.MyAccountStatusViewSchema",
    "اساسبي_ستشيماس_ف_3_مي_اكاونت_مي_اكاونت_سيند_دوكومينت_عرض_ستشيما": "asaaspy.schemas.v3.my_account.MyAccountSendDocumentViewSchema",
    "اساسبي_سيرفيك_اساس_سيرفيك": "asaaspy.service.AsaasService",
    "اساسبي_كلينت_أساس_اساس_HTTP_كلينت": "asaaspy.client.base.AsaasHTTPClient",
    "اساسبي_كلينت_أساس_اساس_HTTP_كلينت_جلب_هتب_كلينت": "asaaspy.client.base.AsaasHTTPClient.get_http_client",
    "اساسبي_كلينت_أساس_اساس_ريساورك": "asaaspy.client.base.AsaasResource",
    "اساسبي_كلينت_أساس_اساس_ريساورك_استدعاء": "asaaspy.client.base.AsaasResource.call",
    "اساسبي_كلينت_أساس_اساس_ريساورك_جلب_قائمة_ريسبونس": "asaaspy.client.base.AsaasResource.get_list_response",
    "اساسبي_كلينت_أساس_اساس_ريساورك_جلب_كلينت": "asaaspy.client.base.AsaasResource.get_client",
    "اساسبي_كلينت_ريساورسيس_بانك_بانك_ريساورك": "asaaspy.client.resources.bank.BankResource",
    "اساسبي_كلينت_ريساورسيس_بانك_بانك_ريساورك_جلب_اكاونت_رقم": "asaaspy.client.resources.bank.BankResource.get_account_number",
    "اساسبي_كلينت_ريساورسيس_بانك_بانك_ريساورك_جلب_اكاونت_ستاتوس": "asaaspy.client.resources.bank.BankResource.get_account_status",
    "اساسبي_كلينت_ريساورسيس_بانك_بانك_ريساورك_جلب_بالانك": "asaaspy.client.resources.bank.BankResource.get_balance",
    "اساسبي_كلينت_ريساورسيس_بانك_بانك_ريساورك_جلب_ترانساكتيونس": "asaaspy.client.resources.bank.BankResource.get_transactions",
    "اساسبي_كلينت_ريساورسيس_بيكس_بيكس_ريساورك": "asaaspy.client.resources.pix.PixResource",
    "اساسبي_كلينت_ريساورسيس_بيكس_بيكس_ريساورك_إنشاء_عشوائي_مفتاح": "asaaspy.client.resources.pix.PixResource.create_random_key",
    "اساسبي_كلينت_ريساورسيس_بيكس_بيكس_ريساورك_إنشاء_قركود": "asaaspy.client.resources.pix.PixResource.create_qrcode",
    "اساسبي_كلينت_ريساورسيس_بيكس_بيكس_ريساورك_احذف_قركود": "asaaspy.client.resources.pix.PixResource.delete_qrcode",
    "اساسبي_كلينت_ريساورسيس_بيكس_بيكس_ريساورك_احذف_مفتاح": "asaaspy.client.resources.pix.PixResource.delete_key",
    "اساسبي_كلينت_ريساورسيس_بيكس_بيكس_ريساورك_بي_قركود": "asaaspy.client.resources.pix.PixResource.pay_qrcode",
    "اساسبي_كلينت_ريساورسيس_بيكس_بيكس_ريساورك_جلب_ترانساكتيون": "asaaspy.client.resources.pix.PixResource.get_transaction",
    "اساسبي_كلينت_ريساورسيس_بيكس_بيكس_ريساورك_جلب_ترانساكتيونس": "asaaspy.client.resources.pix.PixResource.get_transactions",
    "اساسبي_كلينت_ريساورسيس_بيكس_بيكس_ريساورك_جلب_مفتاح_حسب_يد": "asaaspy.client.resources.pix.PixResource.get_key_by_id",
    "اساسبي_كلينت_ريساورسيس_بيكس_بيكس_ريساورك_ديكود_قركود": "asaaspy.client.resources.pix.PixResource.decode_qrcode",
    "اساسبي_كلينت_ريساورسيس_بيكس_بيكس_ريساورك_قائمة_مفاتيح": "asaaspy.client.resources.pix.PixResource.list_keys",
    "اساسبي_كلينت_ريساورسيس_بيكس_بيكس_ريساورك_كانسيل_ستشيدوليد_ترانساكتيون": "asaaspy.client.resources.pix.PixResource.cancel_scheduled_transaction",
    "اساسبي_كلينت_ريساورسيس_بيمينت_بيمينت_ريساورك": "asaaspy.client.resources.payment.PaymentResource",
    "اساسبي_كلينت_ريساورسيس_بيمينت_بيمينت_ريساورك_إنشاء": "asaaspy.client.resources.payment.PaymentResource.create",
    "اساسبي_كلينت_ريساورسيس_بيمينت_بيمينت_ريساورك_احذف": "asaaspy.client.resources.payment.PaymentResource.delete",
    "اساسبي_كلينت_ريساورسيس_بيمينت_بيمينت_ريساورك_بوت": "asaaspy.client.resources.payment.PaymentResource.put",
    "اساسبي_كلينت_ريساورسيس_بيمينت_بيمينت_ريساورك_جلب": "asaaspy.client.resources.payment.PaymentResource.get",
    "اساسبي_كلينت_ريساورسيس_بيمينت_بيمينت_ريساورك_كل": "asaaspy.client.resources.payment.PaymentResource.all",
    "اساسبي_كلينت_ريساورسيس_ترانسفير_ترانسفير_ريساورك": "asaaspy.client.resources.transfer.TransferResource",
    "اساسبي_كلينت_ريساورسيس_ترانسفير_ترانسفير_ريساورك_إنشاء": "asaaspy.client.resources.transfer.TransferResource.create",
    "اساسبي_كلينت_ريساورسيس_ترانسفير_ترانسفير_ريساورك_احذف": "asaaspy.client.resources.transfer.TransferResource.delete",
    "اساسبي_كلينت_ريساورسيس_ترانسفير_ترانسفير_ريساورك_جلب_ترانسفيرس": "asaaspy.client.resources.transfer.TransferResource.get_transfers",
    "اساسبي_كلينت_ريساورسيس_ترانسفير_ترانسفير_ريساورك_جلب_حسب_يد": "asaaspy.client.resources.transfer.TransferResource.get_by_id",
    "اساسبي_كلينت_ريساورسيس_سوباكاونتس_سوب_اكاونتس_ريساورك": "asaaspy.client.resources.subaccounts.SubAccountsResource",
    "اساسبي_كلينت_ريساورسيس_سوباكاونتس_سوب_اكاونتس_ريساورك_إنشاء": "asaaspy.client.resources.subaccounts.SubAccountsResource.create",
    "اساسبي_كلينت_ريساورسيس_سوباكاونتس_سوب_اكاونتس_ريساورك_جلب_حسب_يد": "asaaspy.client.resources.subaccounts.SubAccountsResource.get_by_id",
    "اساسبي_كلينت_ريساورسيس_سوباكاونتس_سوب_اكاونتس_ريساورك_قائمة": "asaaspy.client.resources.subaccounts.SubAccountsResource.list",
    "اساسبي_كلينت_ريساورسيس_كوستومير_كوستومير_ريساورك": "asaaspy.client.resources.customer.CustomerResource",
    "اساسبي_كلينت_ريساورسيس_كوستومير_كوستومير_ريساورك_إنشاء": "asaaspy.client.resources.customer.CustomerResource.create",
    "اساسبي_كلينت_ريساورسيس_كوستومير_كوستومير_ريساورك_احذف": "asaaspy.client.resources.customer.CustomerResource.delete",
    "اساسبي_كلينت_ريساورسيس_كوستومير_كوستومير_ريساورك_جلب": "asaaspy.client.resources.customer.CustomerResource.get",
    "اساسبي_كلينت_ريساورسيس_كوستومير_كوستومير_ريساورك_حدّث": "asaaspy.client.resources.customer.CustomerResource.update",
    "اساسبي_كلينت_ريساورسيس_كوستومير_كوستومير_ريساورك_كل": "asaaspy.client.resources.customer.CustomerResource.all",
    "اساسبي_كلينت_ريساورسيس_مي_اكاونت_مي_اكاونت_ريساورك": "asaaspy.client.resources.my_account.MyAccountResource",
    "اساسبي_كلينت_ريساورسيس_مي_اكاونت_مي_اكاونت_ريساورك_أغلق_اكاونت": "asaaspy.client.resources.my_account.MyAccountResource.close_account",
    "اساسبي_كلينت_ريساورسيس_مي_اكاونت_مي_اكاونت_ريساورك_جلب_بيندينج_دوكومينتس": "asaaspy.client.resources.my_account.MyAccountResource.get_pending_documents",
    "اساسبي_كلينت_ريساورسيس_مي_اكاونت_مي_اكاونت_ريساورك_جلب_ستاتوس": "asaaspy.client.resources.my_account.MyAccountResource.get_status",
    "اساسبي_كلينت_ريساورسيس_مي_اكاونت_مي_اكاونت_ريساورك_سيند_دوكومينت": "asaaspy.client.resources.my_account.MyAccountResource.send_document",
    "اساسبي_كونستانتس_API_أساس_URL": "asaaspy.constants.APIBaseURL",
    "اساسبي_يكسيبتيونس_اساس_كلينت_خطأ": "asaaspy.exceptions.AsaasClientError",
}

ASAASPY_CONSTS = {
}

IMPORT_MODULES = ['asaaspy', 'asaaspy.client.base', 'asaaspy.client.resources.bank', 'asaaspy.client.resources.customer', 'asaaspy.client.resources.my_account', 'asaaspy.client.resources.payment', 'asaaspy.client.resources.pix', 'asaaspy.client.resources.subaccounts', 'asaaspy.client.resources.transfer', 'asaaspy.constants', 'asaaspy.exceptions', 'asaaspy.schemas.base', 'asaaspy.schemas.v3.bank', 'asaaspy.schemas.v3.customer', 'asaaspy.schemas.v3.my_account', 'asaaspy.schemas.v3.payment', 'asaaspy.schemas.v3.pix', 'asaaspy.schemas.v3.subaccount', 'asaaspy.schemas.v3.transfer', 'asaaspy.service']
IMPORT_CHECK = r"(?<![\w.])(?:asaaspy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASAASPY_HELP = [
    "# asaaspy - مكتبة asaaspy للغة APL",
]

_ASAASPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asaaspy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASAASPY_CONSTS:
        return ASAASPY_CONSTS[word]
    if word in ASAASPY_FUNCS:
        return ASAASPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASAASPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASAASPY_TOKEN.sub(_asaaspy_replace, text)
