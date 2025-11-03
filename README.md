# MermaidのフローチャートからMicrosoft Agent Frameworkのワークフローを作成/実行するツール

## 概要
* Mermaid記法で記述したフローチャート（flowchart）を解析し、各ノードをAIエージェントとして自動的に構築・実行するツールです。
* フローチャートの各ノードはMicrosoft Agent Frameworkベースのエージェントとして動作し、指示や条件分岐、ファイル操作などを柔軟に実行できます。
* MCPサーバー連携により、外部ツールやファイルシステム操作もワークフロー内で利用可能です。
* 各ノードごとにカスタムインストラクション（プロンプト）を設定でき、複雑な業務フローや自動化処理をノーコードで実現します。
* Mermaidフローチャートを記述したMarkdownファイルと、初期メッセージを指定するだけで、対話的なワークフローを即座に実行できます。

### 前提条件
* 以下のソフトウェアがインストール済みであること
    * Python
    * uv

## 準備
1. このGitリポジトリをclineします。
    ```bash
    git clone https://github.com/knd3dayo/mermaid-workflow.git
    ```

1. 以下のコマンドを実行
    ```batch
    cd mermaid-workflow
    uv sync --prerelease=allow
    ```

1. `.env_template`をコピーして`.env`という名前で保存して編集

1. (任意) フローチャート内でMCPサーバーを使用したい場合は、`.env`に下記設定を追加

    ```
    MCP_SERVER_CONFIG_FILE_PATH=<mcpサーバーの設定ファイルのパス>
    ```
    * `mcpサーバーの設定ファイル`の書式は`cline`と同じ  
    参考：[Cline - Editing MCP Settings Files](https://docs.cline.bot/mcp/configuring-mcp-servers#editing-mcp-settings-files)

1. (任意) フローチャートの各ノードのエージェントにカスタムインストラクションを設定する場合は`.env`に下記設定を追加

    ```
    CUSTOM_INSTRUCTIONS_FILE_PATH=<カスタムインストラクションを記述したファイルのパス>
    ```

## 実行
1. mermaidのフローチャートを記述したmdファイルを準備する。

    例:
    ```mermaid
    flowchart TD
        A[ユーザーが指定したディレクトリのファイル名一覧を表示] --> B[sample2.mdが存在するか確認]
        B -->|yes| C[Bでチェックしたファイルの内容を表示]
        B -->|no| D[処理を終了]
        C --> D
    ```

1. 以下のコマンドを実行

    ```bash
    uv run -m mermaid-workflow -f <mermaidのフローチャートを書いたmdファイル> -m <フローチャートに渡すメッセージ>
    ```

## 実行例
* 上記のワークフロー例を使用。指定したディレクトリに`sample2m.md`が存在する場合
``````batch
C:\mermaid-workflow>uv run -m mermaid_workflow -f src\mermaid_workflow\samples\data\sample2.md  -m ".\src\mermaid_workflow\samples\data"
A: 指定されたディレクトリ .\src\mermaid_workflow\samples\data に含まれるファイル一覧は以下の通りです。

- sample2.md

次のステップに進みます。
B: <yes>
sample2.mdは指定されたディレクトリ（.\src\mermaid_workflow\samples\data）に存在します。
C: sample2.md の内容は以下の通りです。

```   
```mermaid

flowchart TD

    A[ユーザーが指定したディレクトリのファイル名一覧を表示] --> B[sample2.mdが存在するか確認]

    B -->|yes| C[Bでチェックしたファイルの内容を表示]

    B -->|no| D[処理を終了]

    C --> D

```
```

ご希望の内容が表示されました。次に進みます。
D: 指定ディレクトリ内のファイル名一覧表示、sample2.mdの存在確認、その内容の表示が完了しました。  
ワークフローの処理は以上で終了です。何か他にご要望があればお知らせください。


``````

* 上記のワークフロー例を使用。指定したディレクトリに`sample2m.md`が存在しない場合
``````batch
C:\mermaid-workflow>uv run -m mermaid_workflow -f src\mermaid_workflow\samples\data\sample2.md  -m ".\src\mermaid_workflow\samples"   
A: 指定したディレクトリ .\src\mermaid_workflow\samples のファイル・フォルダ一覧です。

- data（ディレクトリ）
- sample1.py
- sample2.py

次に、sample2.mdが存在するか確認します。
B: <no>
指定ディレクトリ（.\src\mermaid_workflow\samples）内に「sample2.md」は存在しません。
D: 指定されたディレクトリにあるファイルは「sample1.py」と「sample2.py」、サブディレクトリとして「data」です。「sample2.md」は存在しません。

よって、ここで処理を終了します。ご確認ありがとうございました。他にご要望があればお知らせください。
``````
