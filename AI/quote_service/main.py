from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional
from decimal import Decimal, ROUND_HALF_UP

app = FastAPI(title="Quotation Microservice", version="1.0.0")

def quantize(d: Decimal) -> Decimal:
    return d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

class Item(BaseModel):
    sku: str
    qty: int = Field(gt=0)
    unit_cost: float = Field(ge=0)
    margin_pct: float = Field(ge=0)

class Client(BaseModel):
    name: str
    contact: EmailStr
    lang: Optional[str] = "en"

class QuoteRequest(BaseModel):
    client: Client
    currency: str = "SAR"
    items: List[Item]
    delivery_terms: Optional[str]
    notes: Optional[str]

class LineResponse(BaseModel):
    sku: str
    qty: int
    unit_cost: Decimal
    margin_pct: Decimal
    price_per_unit: Decimal
    line_total: Decimal

class QuoteResponse(BaseModel):
    client: Client
    currency: str
    lines: List[LineResponse]
    grand_total: Decimal
    email_draft_en: str
    email_draft_ar: str

@app.post("/quote", response_model=QuoteResponse)
def create_quote(req: QuoteRequest):
    if not req.items:
        raise HTTPException(status_code=400, detail="At least one item is required.")

    lines: List[LineResponse] = []
    grand = Decimal("0.00")

    for it in req.items:
        unit = Decimal(str(it.unit_cost))
        margin = Decimal(str(it.margin_pct)) / Decimal("100")
        price_per_unit = quantize(unit * (Decimal("1") + margin))
        line_total = quantize(price_per_unit * Decimal(it.qty))
        grand += line_total

        lines.append(LineResponse(
            sku=it.sku,
            qty=it.qty,
            unit_cost=quantize(unit),
            margin_pct=quantize(Decimal(str(it.margin_pct))),
            price_per_unit=price_per_unit,
            line_total=line_total
        ))

    grand = quantize(grand)

    items_summary = "\n".join([
        f"- {l.sku}: {l.qty} pcs @ {l.price_per_unit} {req.currency} (line total {l.line_total} {req.currency})"
        for l in lines
    ])

    email_en = f"""Subject: Quotation — {req.client.name}\n\nDear {req.client.name},\n\nPlease find below our quotation:\n\n{items_summary}\n\nGrand Total: {grand} {req.currency}\nDelivery: {req.delivery_terms or 'TBD'}\nNotes: {req.notes or '-'}\n\nRegards,\nSales Team\n"""

    email_ar = f"""الموضوع: عرض سعر — {req.client.name}\n\nالسيد/ة {req.client.name} المحترم/ة،\n\nيرجى الاطلاع على عرض السعر أدناه:\n\n{items_summary}\n\nالإجمالي: {grand} {req.currency}\nالتسليم: {req.delivery_terms or 'غير محدد'}\nملاحظات: {req.notes or '-'}\n\nمع التحية،\nفريق المبيعات\n"""

    return QuoteResponse(
        client=req.client,
        currency=req.currency,
        lines=lines,
        grand_total=grand,
        email_draft_en=email_en,
        email_draft_ar=email_ar
    )
