from flask import Blueprint, jsonify

from models import (
    ArtisanStory,
    User,
    ArtisanProfile
)

stories_bp = Blueprint(
    "stories",
    __name__,
    url_prefix="/api/stories"
)

# ==================================
# GET ALL ARTISAN STORIES
# ==================================

@stories_bp.route("/", methods=["GET"])
def get_stories():

    stories = ArtisanStory.query.order_by(
        ArtisanStory.created_at.desc()
    ).all()

    result = []

    for story in stories:

        artisan = User.query.get(
            story.artisan_id
        )

        profile = ArtisanProfile.query.filter_by(
            user_id=story.artisan_id
        ).first()

        result.append({

            "id": story.id,

            "title": story.title,

            "story": story.story,

            "image_url": story.image_url,

            "video_url": story.video_url,

            "created_at":
            story.created_at.strftime(
                "%d %b %Y"
            ),

            "artisan": {

                "id":
                artisan.id if artisan else None,

                "full_name":
                artisan.full_name if artisan else "",

                "profile_image":
                artisan.profile_image if artisan else "",

                "specialization":
                profile.specialization
                if profile else "",

                "location":
                profile.location
                if profile else "",

                "verified":
                profile.verified
                if profile else False
            }
        })

    return jsonify(result)