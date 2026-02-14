def process_order(order, db):
    try:
        db.save(order)
        return True
    except Exception as e:
        raise e
