# Google Drive Connector Design

## 1. Objective
Connect Google Drive with the Enterprise RAG system
to ingest and synchronize company documents.

## 2. Connector Workflow

1. Authenticate using Google Drive API.
2. Fetch documents from the configured folder.
3. Read document metadata.
4. Download new or modified documents.
5. Extract document content.
6. Generate document chunks.
7. Attach metadata to each chunk.
8. Store chunks in the vector database.

## 3. Metadata Fields

Each document should contain:

- document_id
- file_name
- source
- created_at
- modified_at
- last_synced_at
- allowed_roles
- content_hash

## 4. Sync Schedule

- Run synchronization every 1 hour.
- Check for newly created documents.
- Check for modified documents.
- Skip unchanged documents.
- Detect deleted documents and remove or deactivate
  their indexed content.

## 5. last_synced_at Logic

1. Read the previous last_synced_at timestamp.
2. Fetch documents modified after the previous sync.
3. Compare document content hashes.
4. If the hash is unchanged, skip indexing.
5. If the hash changes, reprocess and update the index.
6. Update last_synced_at after successful processing.

## 6. Security

- Use secure API authentication.
- Never expose API credentials.
- Apply role-based access control.
- Employee users must not retrieve HR-only documents.
- Log synchronization errors.

## 7. Expected Result

The connector should synchronize Google Drive
documents automatically every hour.

New and modified documents should be indexed.
Unchanged documents should be skipped.
Document access must follow user roles.

## 8. Implementation Status

Design completed.
Actual Google Drive API integration is pending.