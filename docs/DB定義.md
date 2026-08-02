# DB定義

## ER図

```mermaid
erDiagram

  memos }|..|{ memo_tags : "メモへのタグ付け"
  tags }|..|{ memo_tags : "メモへのタグ付け"
  dirs ||..o{ memos : "ディレクトリへの所属"

  memos{
    integer id PK "memoId"
    integer dir_id  "所属ディレクトリID"
    text content  "メモ内容"
  }

  dirs{
    integer id PK "dirId"
    integer parent_id  "親ID"
    text dir_name "ディレクトリ名"
  }

  tags{
    integer id PK "tagId"
    text tag_name  "タグ名"
  }

  memo_tags{
    integer memo_id PK "memoId"
    integer tag_id PK "tagId"
  }

```

## 各テーブル定義詳細

### memos

| 物理名 | 論理名 | 型 | PK | FK | NOT NULL | UNIQUE | DEFAULT | CHECK | 備考 |
| --- | --- | --- | :---: | :---: | :---: | :---: | --- | --- | --- |
| id | ID | integer | ✓ | - | ✓ | - | AUTO_INCREMENT | - | - |
| dir_id | 所属ディレクトリID | integer | - | ✓ | ✓ | - | - | - | - |
| title | タイトル | text | - | - | - | - | - | - | - |
| content | メモ内容 | text | - | - | - | - | - | - | - |

### dirs

| 物理名 | 論理名 | 型 | PK | FK | NOT NULL | UNIQUE | DEFAULT | CHECK | 備考 |
| --- | --- | --- | :---: | :---: | :---: | :---: | --- | --- | --- |
| id | dirId | integer | ✓ | - | ✓ | - | AUTO_INCREMENT | - | - |
| parent_id | 親ID | integer | - | - | - | - | - | - | 親ディレクトのID。最上位ディレクトリならばNull |
| dir_name | ディレクトリ名 | text | - | - | - | - | - | - | - |

### tags

| 物理名 | 論理名 | 型 | PK | FK | NOT NULL | UNIQUE | DEFAULT | CHECK | 備考 |
| --- | --- | --- | :---: | :---: | :---: | :---: | --- | --- | --- |
| id | ID | integer | ✓ | - | ✓ | - | AUTO_INCREMENT | - | - |
| tag_name | タグ名 | text | - | - | - | - | - | - | - |

### memo_tags

| 物理名 | 論理名 | 型 | PK | FK | NOT NULL | UNIQUE | DEFAULT | CHECK | 備考 |
| --- | --- | --- | :---: | :---: | :---: | :---: | --- | --- | --- |
| memo_id | memoID | integer | ✓ | ✓ | ✓ | - | - | - | - |
| tag_id | tagID | integer | ✓ | ✓ | ✓ | - | - | - | - |
