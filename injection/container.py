from dependency_injector import containers, providers
from services.utility.token import TokenService
from services.user.user import UserService
from services.auth.auth import AuthService
from services.mandatory_clause.mandatory_clause import MandatoryClauseService
from services.category.category import CategoryService
from services.status.status import StatusService
from services.role.role import RoleService
from services.schedule_of_authority.schedule_authority import ScheduleAuthorityService
from services.signature.signature import SignatureService
from services.template.template import TemplateService
from services.contract.contract import ContractService
from services.priority.priority import PriorityService
from services.deliverable.deliverable import DeliverableService


class Services(containers.DeclarativeContainer):
    token_service = providers.Singleton(TokenService)

    user_service = providers.Singleton(UserService, token_service=token_service)

    auth_service = providers.Singleton(
        AuthService, user_service=user_service, token_service=token_service
    )

    mandatory_clause_service = providers.Singleton(MandatoryClauseService)
    category_service = providers.Singleton(CategoryService)
    status_service = providers.Singleton(StatusService)
    role_service = providers.Singleton(RoleService)
    schedule_authority_service = providers.Singleton(ScheduleAuthorityService)
    signature_service = providers.Singleton(SignatureService)
    template_service = providers.Singleton(TemplateService)
    contract_service = providers.Singleton(ContractService)
    priority_service = providers.Singleton(PriorityService)
    deliverable_service = providers.Singleton(
        DeliverableService, contract_service=contract_service
    )


class Application(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(
        modules=[
            "routes.auth",
            "routes.users",
            "routes.mandatory_clauses",
            "routes.categories",
            "routes.roles",
            "routes.status",
            "routes.schedule_authorities",
            "routes.signatures",
            "routes.templates",
            "routes.contracts",
            "routes.priorities",
            "routes.deliverables",
        ]
    )

    services = providers.Container(Services)


container = Application()
container.wire(
    modules=[
        "routes.auth",
        "routes.users",
        "routes.mandatory_clauses",
        "routes.categories",
        "routes.roles",
        "routes.status",
        "routes.schedule_authorities",
        "routes.signatures",
        "routes.templates",
        "routes.contracts",
        "routes.priorities",
        "routes.deliverables",
    ]
)
