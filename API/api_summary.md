cat << 'EOF' > API/api_summary.md
# REST API Inspection Summary

**Student:** Ayush Keshri (`YOUR_ROLL_NUMBER`) | **GitHub:** [keshriayush120-png](https://github.com/keshriayush120-png)

## 1. GitHub Users API
- **Endpoint:** `https://api.github.com/users/keshriayush120-png`
- **Method:** `GET`
- **Response Format:** JSON object (`API/github_profile.json`)
- **Extracted Fields (`jq`):**
  - `login`: `keshriayush120-png`
  - `name`: [FROM_jq_OUTPUT]
  - `public_repos`: [FROM_jq_OUTPUT]
  - `followers`: [FROM_jq_OUTPUT]
  - `created_at`: [FROM_jq_OUTPUT]

## 2. JSONPlaceholder Posts API
- **Endpoint:** `https://jsonplaceholder.typicode.com/posts`
- **Method:** `GET`
- **Response Format:** JSON array of post objects (`API/sample_posts.json`)
- **Total Records (`jq length`):** `100`
- **Object Schema:** `userId`, `id`, `title`, `body`
EOF
