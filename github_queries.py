"""GitHub GraphQL v4 API queries for profile statistics."""


class GitHubGraphQLQueries:
    """GraphQL query templates for fetching GitHub profile data."""

    # User profile info: repos, stars, followers.
    # Branch/commit fields are intentionally excluded because fine-grained
    # PATs may allow repository metadata while denying branch access.
    USER_PROFILE_QUERY = """
    query($first: Int!, $after: String) {
      viewer {
        id
        login
        followers {
          totalCount
        }
        repositories(first: $first, after: $after, affiliations: [OWNER]) {
          totalCount
          pageInfo {
            hasNextPage
            endCursor
          }
          nodes {
            id
            name
            owner {
              login
            }
            stargazerCount
          }
        }
      }
    }
    """

    # Fetch commit history for a specific repo (paginated)
    REPO_COMMIT_HISTORY_QUERY = """
    query($owner: String!, $name: String!, $first: Int!, $after: String, $authorId: ID!) {
      repository(owner: $owner, name: $name) {
        id
        defaultBranchRef {
          target {
            ... on Commit {
              history(first: $first, after: $after, author: {id: $authorId}) {
                totalCount
                pageInfo {
                  hasNextPage
                  endCursor
                }
                nodes {
                  oid
                  additions
                  deletions
                  committedDate
                }
              }
            }
          }
        }
      }
    }
    """

    # Get repo summary: total commits, total LOC changes
    REPO_SUMMARY_QUERY = """
    query($owner: String!, $name: String!, $authorId: ID!) {
      repository(owner: $owner, name: $name) {
        id
        name
        defaultBranchRef {
          target {
            ... on Commit {
              history(first: 1, author: {id: $authorId}) {
                totalCount
              }
            }
          }
        }
      }
    }
    """

    @staticmethod
    def get_user_profile_variables(first: int = 100, after: str = None) -> dict:
        """Variables for user profile query."""
        return {"first": first, "after": after}

    @staticmethod
    def get_repo_commit_history_variables(
        owner: str, name: str, author_id: str, first: int = 100, after: str = None
    ) -> dict:
        """Variables for repo commit history query."""
        return {"owner": owner, "name": name, "authorId": author_id,
                "first": first, "after": after}

    @staticmethod
    def get_repo_summary_variables(owner: str, name: str, author_id: str) -> dict:
        """Variables for repo summary query."""
        return {"owner": owner, "name": name, "authorId": author_id}
