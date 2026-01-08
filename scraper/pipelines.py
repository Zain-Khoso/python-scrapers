import pymongo
from itemadapter import ItemAdapter


class MongoPipeline:
    def __init__(self, mongo_uri, mongo_db, bulk_size):
        self.mongo_uri = mongo_uri
        self.mongo_db = mongo_db
        self.bulk_size = bulk_size
        self.buffer = []

    @classmethod
    def from_crawler(cls, crawler):
        return cls(
            mongo_uri=crawler.settings.get("MONGO_URI", "mongodb://localhost:27017"),
            mongo_db=crawler.settings.get("MONGO_DATABASE", "test_database"),
            bulk_size=crawler.settings.get("MONGO_BULK_SIZE", 100),
        )

    def open_spider(self, spider):
        self.client = pymongo.MongoClient(self.mongo_uri)
        self.db = self.client[self.mongo_db]
        self.collection = self.db[spider.name]

    def close_spider(self, spider):
        if self.buffer:
            self.collection.insert_many(self.buffer)
        self.client.close()

    def process_item(self, item, spider):
        self.buffer.append(ItemAdapter(item).asdict())

        if len(self.buffer) >= self.bulk_size:
            self.collection.insert_many(self.buffer)
            self.buffer = []

        return item
