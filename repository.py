from datasets import load_from_disk
import os

class BillRepository:
    def __init__(self, path="local_dataset"):
        self.path = path

    def get_featured_bills(self, count=5):
        if not os.path.exists(self.path):
            return self._get_mock_data()
        
        ds = load_from_disk(self.path)
  
        sample = ds["train"].select(range(count))

        return [self._format_bill(row) for row in sample]
    def _format_bill(self, row):
            # We map the actual keys from your print(row.keys()) output
            content = row.get("content", "")
            
            return {
                "id": row.get("id", "N/A"),
                "title": f"{row.get('document_type', 'Bill')} No. {row.get('document_number', '???')}",
                "summary": (content[:150] + '...') if len(content) > 150 else content,
                "author": f"Congress No. {row.get('congress', 'Unknown')}",
                "status": "Official Document"
            }
    def _get_mock_data(self):
        return [{
            "id": "HB-101",
            "title": "The Clean Energy Act",
            "summary": "A proposal to increase solar subsidies.",
            "author": "Rep. Jane Doe",
            "status": "In Committee"
        }]