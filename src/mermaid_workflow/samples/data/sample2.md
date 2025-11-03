```mermaid
flowchart TD
    A[ユーザーが指定したディレクトリのファイル名一覧を表示] --> B[sample2.mdが存在するか確認]
    B -->|yes| C[Bでチェックしたファイルの内容を表示]
    B -->|no| D[処理を終了]
    C --> D
```