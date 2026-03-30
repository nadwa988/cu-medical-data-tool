class CSVValidator:

    def validate_headers(self, headers):
        required = {"batch_id","timestamp","reading1","reading2","reading3",
                    "reading4","reading5","reading6","reading7","reading8",
                    "reading9","reading10"}
        return set(headers) == required

    def validate_row(self, row, batch_ids):
        # Check row length
        if len(row) < 3:
            return False

        batch_id = row[0]

        # Check duplicate batch_id
        if batch_id in batch_ids:
            return False
        batch_ids.add(batch_id)

        # Check value range
        for value in row[2:]:
            try:
                if float(value) >= 10:
                    return False
            except:
                return False

        return True