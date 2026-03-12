from rest_framework.routers import DefaultRouter

import api.views.service as views

router = DefaultRouter()
router.register("service", views.ServiceModelViewSet)

urlpatterns = router.urls