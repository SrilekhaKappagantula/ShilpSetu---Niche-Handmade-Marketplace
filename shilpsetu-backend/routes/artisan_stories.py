from flask import Blueprint, jsonify, request

from models import (
    db,
    User,
    ArtisanStory
)

from utils.jwt_helper import verify_token

artisan_stories_bp = Blueprint(
    "artisan_stories",
    __name__,
    url_prefix="/api/artisan/stories"
)

def get_current_user():

    auth_header = request.headers.get(
        "Authorization"
    )

    if not auth_header:
        return None

    try:
        token = auth_header.split(" ")[1]
    except:
        return None

    return verify_token(token)

@artisan_stories_bp.route("/", methods=["GET"])
def get_stories():

    payload = get_current_user()

    if not payload:
        return jsonify({
            "success": False
        }), 401

    artisan_id = payload["id"]

    stories = (
        ArtisanStory.query
        .filter_by(
            artisan_id=artisan_id
        )
        .order_by(
            ArtisanStory.created_at.desc()
        )
        .all()
    )

    return jsonify({
        "success": True,
        "stories": [
            {
                "id": s.id,
                "title": s.title,
                "story": s.story,
                "image_url": s.image_url,
                "video_url": s.video_url,
                "created_at": s.created_at
            }
            for s in stories
        ]
    })

@artisan_stories_bp.route(
    "/<int:story_id>",
    methods=["GET"]
)
def get_story(story_id):

    payload = get_current_user()

    if not payload:
        return jsonify({
            "success": False
        }), 401

    story = ArtisanStory.query.get_or_404(
        story_id
    )

    return jsonify({
        "success": True,
        "story": {
            "id": story.id,
            "title": story.title,
            "story": story.story,
            "image_url": story.image_url,
            "video_url": story.video_url
        }
    })

@artisan_stories_bp.route(
    "/",
    methods=["POST"]
)
def create_story():

    payload = get_current_user()

    artisan_id = payload["id"]

    data = request.get_json()

    story = ArtisanStory(
        artisan_id=artisan_id,
        title=data["title"],
        story=data["story"],
        image_url=data.get(
            "image_url"
        ),
        video_url=data.get("video_url")
    )

    db.session.add(story)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Story added"
    })

@artisan_stories_bp.route(
    "/<int:story_id>",
    methods=["PUT"]
)
def update_story(story_id):

    payload = get_current_user()

    artisan_id = payload["id"]

    story = ArtisanStory.query.filter_by(
        id=story_id,
        artisan_id=artisan_id
    ).first_or_404()

    data = request.get_json()

    story.title = data["title"]
    story.story = data["story"]
    story.image_url = data.get(
        "image_url"
    )
    story.video_url = data.get("video_url")

    db.session.commit()

    return jsonify({
        "success": True
    })

@artisan_stories_bp.route(
    "/<int:story_id>",
    methods=["DELETE"]
)
def delete_story(story_id):

    payload = get_current_user()

    artisan_id = payload["id"]

    story = ArtisanStory.query.filter_by(
        id=story_id,
        artisan_id=artisan_id
    ).first_or_404()

    db.session.delete(story)
    db.session.commit()

    return jsonify({
        "success": True
    })