from rest_framework.routers import DefaultRouter

import api.views.queue as views

router = DefaultRouter()
router.register("queue", views.QueueModelViewSet)

urlpatterns = router.urls