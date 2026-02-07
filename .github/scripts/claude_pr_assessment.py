#!/usr/bin/env python3
"""
Claude AI PR Assessment Script
Analyzes student weekly submissions using Claude's vision capabilities.
"""
import os
import re
import base64
import argparse
import requests
from github import Github
from anthropic import Anthropic


def extract_week_from_title(title):
    """Extract week number from PR title"""
    match = re.search(r'Week\s+(\d+)', title, re.IGNORECASE)
    return int(match.group(1)) if match else None


def get_badge_criteria(week_num):
    """
    Load badge criteria from badge-criteria.json in the badge repo.
    For now, returns a placeholder structure. This should be updated
    to fetch from the actual badge repository.
    """
    # TODO: Fetch from badge repository once onboarding is complete
    # For now, return basic criteria structure
    return {
        'week': week_num,
        'name': f'Week {week_num} Badge',
        'criteria': {
            'requirements': [
                'Complete the weekly project objectives',
                'Provide clear documentation',
                'Include evidence (screenshots, links)',
                'Demonstrate understanding through writeup'
            ]
        }
    }


def get_pr_images(pr_body, pr_comments):
    """Extract image URLs from PR body and comments"""
    all_text = pr_body + '\n'.join(pr_comments)
    # Match markdown image syntax and direct URLs
    pattern = r'!\[.*?\]\((https://[^\)]+\.(?:png|jpg|jpeg|gif))\)'
    images = re.findall(pattern, all_text)

    # Also look for GitHub user-attachments
    attachment_pattern = r'(https://user-images\.githubusercontent\.com/[^\s\)]+)'
    images.extend(re.findall(attachment_pattern, all_text))

    # Also look for GitHub-hosted images
    github_pattern = r'(https://github\.com/[^\s\)]+/assets/[^\s\)]+\.(?:png|jpg|jpeg|gif))'
    images.extend(re.findall(github_pattern, all_text))

    return list(set(images))  # Remove duplicates


def analyze_with_claude(pr_data, badge_criteria):
    """Send to Claude for vision analysis"""
    client = Anthropic(api_key=os.environ['ANTHROPIC_API_KEY'])

    # Build assessment prompt
    criteria_text = '\n'.join([f"- {req}" for req in badge_criteria['criteria']['requirements']])

    content = [
        {
            "type": "text",
            "text": f"""You are reviewing a DevOps student's weekly submission for Derna DevOps mentorship program.

**Week {badge_criteria['week']}: {badge_criteria['name']}**

**Required Criteria:**
{criteria_text}

**Student Submission:**
Title: {pr_data['title']}
Author: {pr_data['author']}

Description:
{pr_data['body']}

**Your Task:**
Based on the submission description and attached evidence (screenshots, links), provide:

1. **Criteria Met:** Which requirements were completed? (✓ or ✗ for each)
2. **Quality Assessment:** Rate overall quality (Excellent/Good/Needs Improvement)
3. **Evidence Analysis:** Assess screenshots and artifacts provided
4. **Specific Feedback:** 2-3 concrete suggestions for improvement
5. **Badge Recommendation:** Should this student receive the "{badge_criteria['name']}" badge? (Yes/No/With Revisions)

Be constructive, specific, and encouraging. Focus on learning, not perfection.
This is an AI-assisted review. The mentor will make the final decision.
"""
        }
    ]

    # Add images from PR
    for img_url in pr_data['images'][:5]:  # Limit to 5 images max
        try:
            response = requests.get(img_url, timeout=10)
            if response.status_code == 200:
                b64_img = base64.standard_b64encode(response.content).decode("utf-8")
                # Detect image type from URL
                img_type = "image/png"
                if img_url.lower().endswith('.jpg') or img_url.lower().endswith('.jpeg'):
                    img_type = "image/jpeg"
                elif img_url.lower().endswith('.gif'):
                    img_type = "image/gif"

                content.append({
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": img_type,
                        "data": b64_img
                    }
                })
        except Exception as e:
            print(f"Failed to fetch image {img_url}: {e}")

    # Call Claude
    try:
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1500,
            messages=[{"role": "user", "content": content}]
        )
        return message.content[0].text
    except Exception as e:
        return f"⚠️ AI Assessment Failed: {str(e)}\n\nMentor review still required."


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', required=True, help='Repository in owner/name format')
    parser.add_argument('--pr', required=True, type=int, help='Pull request number')
    args = parser.parse_args()

    # Get PR details
    gh = Github(os.environ['GITHUB_TOKEN'])
    repo = gh.get_repo(args.repo)
    pr = repo.get_pull(args.pr)

    # Extract data
    week_num = extract_week_from_title(pr.title)
    if not week_num:
        print("Could not extract week number from PR title")
        with open('assessment.txt', 'w') as f:
            f.write("⚠️ Could not determine week number from PR title. Please use format: 'Week [X] Submission - [Name]'")
        return

    badge_criteria = get_badge_criteria(week_num)

    pr_data = {
        'title': pr.title,
        'author': pr.user.login,
        'body': pr.body or '',
        'images': get_pr_images(pr.body or '', [c.body for c in pr.get_comments()])
    }

    # Run Claude assessment
    assessment = analyze_with_claude(pr_data, badge_criteria)

    # Save for GitHub Action
    with open('assessment.txt', 'w') as f:
        f.write(assessment)

    print("Assessment complete")
    if pr_data['images']:
        print(f"Analyzed {len(pr_data['images'])} images")


if __name__ == '__main__':
    main()
