from datetime import date
from decimal import Decimal

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, registry

table_registry = registry()


@table_registry.mapped_as_dataclass()
class Customer:
    __tablename__ = 'customers'

    id: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[str]
    fn: Mapped[bool]  # if is in marketing or not
    active: Mapped[bool]
    club_member: Mapped[str | None] = mapped_column(nullable=True)
    fashion_news_frequency: Mapped[str | None] = mapped_column(nullable=True)
    age: Mapped[int | None] = mapped_column(nullable=True)
    postal_code: Mapped[str]


@table_registry.mapped_as_dataclass()
class Article:
    __tablename__ = 'articles'

    id: Mapped[str] = mapped_column(primary_key=True)
    product_code: Mapped[str]
    prod_name: Mapped[str]
    product_type_no: Mapped[int]
    product_type_name: Mapped[str]
    product_group_name: Mapped[str]

    graphical_appearance_no: Mapped[int]
    graphical_appearance_name: Mapped[str]

    colour_group_code: Mapped[int]
    colour_group_name: Mapped[str]

    perceived_colour_value_id: Mapped[int]
    perceived_colour_value_name: Mapped[str]
    perceived_colour_master_id: Mapped[int]
    perceived_colour_master_name: Mapped[str]

    department_no: Mapped[int]
    department_name: Mapped[str]
    index_code: Mapped[str]
    index_name: Mapped[str]
    index_group_no: Mapped[int]
    index_group_name: Mapped[str]

    section_no: Mapped[int]
    section_name: Mapped[str]

    garment_group_no: Mapped[int]
    garment_group_name: Mapped[str]

    detail_desc: Mapped[str] = mapped_column(nullable=True)


@table_registry.mapped_as_dataclass()
class Transactions:
    __tablename__ = 'transactions'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    t_dat: Mapped[date]
    price: Mapped[Decimal]
    sales_channel_id: Mapped[int]
    customer_id: Mapped[int] = mapped_column(
        ForeignKey("customers.id"), index=True
    )
    article_id: Mapped[int] = mapped_column(
        ForeignKey("articles.id"), index=True
    )
