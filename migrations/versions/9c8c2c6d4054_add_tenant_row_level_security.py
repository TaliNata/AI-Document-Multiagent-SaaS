"""Add tenant row level security."""

from alembic import op

revision = "9c8c2c6d4054"
down_revision = "f0f65c0da5b4"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Enable RLS.
    tables = [
        "organizations",
        "users",
        "documents",
        "conversations",
        "document_chunks",
        "document_entities",
        "messages",
    ]

    for table in tables:
        op.execute(f"ALTER TABLE {table} ENABLE ROW LEVEL SECURITY")

        policies = [
            ("organizations_tenant_isolation", "organizations"),
            ("users_tenant_isolation", "users"),
            ("documents_tenant_isolation", "documents"),
            ("conversations_tenant_isolation", "conversations"),
            ("document_chunks_tenant_isolation", "document_chunks"),
            ("document_entities_tenant_isolation", "document_entities"),
            ("messages_tenant_isolation", "messages"),
        ]

    for policy, table in policies:
        op.execute(f"DROP POLICY IF EXISTS {policy} ON {table}")

    # Organization policy.
    op.execute("""
        CREATE POLICY organizations_tenant_isolation
        ON organizations
        USING (
            id = current_setting('app.current_org_id', true)::uuid
        )
        WITH CHECK (
            id = current_setting('app.current_org_id', true)::uuid
        )
    """)

    # User policy.
    op.execute("""
        CREATE POLICY users_tenant_isolation
        ON users
        USING (
            organization_id =
            current_setting('app.current_org_id', true)::uuid
        )
        WITH CHECK (
            organization_id =
            current_setting('app.current_org_id', true)::uuid
        )
    """)

    # Document policy.
    op.execute("""
        CREATE POLICY documents_tenant_isolation
        ON documents
        USING (
            organization_id =
            current_setting('app.current_org_id', true)::uuid
        )
        WITH CHECK (
            organization_id =
            current_setting('app.current_org_id', true)::uuid
        )
    """)

    # Conversation policy.
    op.execute("""
        CREATE POLICY conversations_tenant_isolation
        ON conversations
        USING (
            organization_id =
            current_setting('app.current_org_id', true)::uuid
        )
        WITH CHECK (
            organization_id =
            current_setting('app.current_org_id', true)::uuid
        )
    """)

    # Document chunks policy.
    op.execute("""
        CREATE POLICY document_chunks_tenant_isolation
        ON document_chunks
        USING (
            EXISTS (
                SELECT 1
                FROM documents d
                WHERE d.id = document_chunks.document_id
                  AND d.organization_id =
                      current_setting('app.current_org_id', true)::uuid
            )
        )
        WITH CHECK (
            EXISTS (
                SELECT 1
                FROM documents d
                WHERE d.id = document_chunks.document_id
                  AND d.organization_id =
                      current_setting('app.current_org_id', true)::uuid
            )
        )
    """)

    # Document entities policy.
    op.execute("""
        CREATE POLICY document_entities_tenant_isolation
        ON document_entities
        USING (
            EXISTS (
                SELECT 1
                FROM documents d
                WHERE d.id = document_entities.document_id
                  AND d.organization_id =
                      current_setting('app.current_org_id', true)::uuid
            )
        )
        WITH CHECK (
            EXISTS (
                SELECT 1
                FROM documents d
                WHERE d.id = document_entities.document_id
                  AND d.organization_id =
                      current_setting('app.current_org_id', true)::uuid
            )
        )
    """)

    # Messages policy.
    op.execute("""
        CREATE POLICY messages_tenant_isolation
        ON messages
        USING (
            EXISTS (
                SELECT 1
                FROM conversations c
                WHERE c.id = messages.conversation_id
                  AND c.organization_id =
                      current_setting('app.current_org_id', true)::uuid
            )
        )
        WITH CHECK (
            EXISTS (
                SELECT 1
                FROM conversations c
                WHERE c.id = messages.conversation_id
                  AND c.organization_id =
                      current_setting('app.current_org_id', true)::uuid
            )
        )
    """)

    # Login lookup function.
    op.execute("""
        CREATE OR REPLACE FUNCTION public.lookup_user_for_login(
            p_email text
        )
        RETURNS TABLE (
            id uuid,
            organization_id uuid,
            hashed_password text,
            is_active boolean
        )
        LANGUAGE sql
        SECURITY DEFINER
        SET search_path = pg_catalog, public
        AS $$
            SELECT
                u.id,
                u.organization_id,
                u.hashed_password::text,
                u.is_active
            FROM public.users AS u
            WHERE u.email = lower(p_email)
            LIMIT 1;
        $$
    """)

    op.execute("""
        REVOKE ALL ON FUNCTION
        public.lookup_user_for_login(text) FROM PUBLIC
    """)

    op.execute("""
        GRANT EXECUTE ON FUNCTION
        public.lookup_user_for_login(text) TO ai_app_user
    """)


def downgrade() -> None:
    op.execute("DROP FUNCTION IF EXISTS public.lookup_user_for_login(text)")

    policies = [
        ("messages_tenant_isolation", "messages"),
        ("document_entities_tenant_isolation", "document_entities"),
        ("document_chunks_tenant_isolation", "document_chunks"),
        ("conversations_tenant_isolation", "conversations"),
        ("documents_tenant_isolation", "documents"),
        ("users_tenant_isolation", "users"),
        ("organizations_tenant_isolation", "organizations"),
    ]

    for policy, table in policies:
        op.execute(f"DROP POLICY IF EXISTS {policy} ON {table}")

    tables = [
        "messages",
        "document_entities",
        "document_chunks",
        "conversations",
        "documents",
        "users",
        "organizations",
    ]

    for table in tables:
        op.execute(f"ALTER TABLE {table} DISABLE ROW LEVEL SECURITY")
