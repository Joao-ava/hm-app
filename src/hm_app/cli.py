import csv
from datetime import date
from decimal import Decimal
from pathlib import Path

from faker import Faker
from sqlalchemy.orm import Session

from hm_app.data import get_data_path
from hm_app.database import engine
from hm_app.models import Article, Customer, Transactions

faker = Faker()


def handle_entity(filepath: Path, entity_name: str, make_entity,
                  batch_size=20_000):
    with open(filepath, encoding='utf-8') as file, Session(engine) as session:
        reader = csv.reader(file)
        for index, line in enumerate(reader):
            if index == 0:
                continue

            entity = make_entity(line)
            session.add(entity)
            print(f'{entity_name}: {index}', end='\r')

            if index % batch_size == 0:
                session.commit()

        print()
        session.commit()


def handle_customer(values: list[str]):
    (customer_id, fn, active, club_member_status,
    fashion_news_frequency, age, postal_code) = values

    club_member_status if club_member_status else None
    return Customer(id=customer_id, name=faker.name(),
                    active=active == '1.0', fn=fn == '1.0',
                    club_member=club_member_status,
                    age=int(age) if age else None,
                    fashion_news_frequency=fashion_news_frequency,
                    postal_code=postal_code)


def handle_article(values: list[str]):
    return Article(id=values[0], product_code=values[1], prod_name=values[2],
                   product_type_no=values[3], product_type_name=values[4],
                   product_group_name=values[5],
                   graphical_appearance_no=values[6],
                   graphical_appearance_name=values[7],
                   colour_group_code=values[8], colour_group_name=values[9],
                   perceived_colour_value_id=values[10],
                   perceived_colour_value_name=values[11],
                   perceived_colour_master_id=values[12],
                   perceived_colour_master_name=values[13],
                   department_no=values[14], department_name=values[15],
                   index_code=values[16], index_name=values[17],
                   index_group_no=values[18], index_group_name=values[19],
                   section_no=values[20], section_name=values[21],
                   garment_group_no=values[22], garment_group_name=values[23],
                   detail_desc=values[24])


def handle_transactions(values: list[str]):
    year, month, day = [int(item) for item in values[0].split('-')]

    return Transactions(t_dat=date(year, month, day), customer_id=values[1],
                        article_id=values[2], price=Decimal(values[3]),
                        sales_channel_id=values[4])


def main():
    data_path = Path(get_data_path())
    handle_entity(data_path / 'customers.csv', 'customer', handle_customer)
    handle_entity(data_path / 'articles.csv', 'article', handle_article)
    handle_entity(data_path / 'transactions_train.csv', 'transaction',
                  handle_transactions)
