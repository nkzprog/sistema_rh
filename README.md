# ConnectaHub - Portal Interno

`ConnectaHub` é o projeto do portal interno de gerenciamento de uma empresa fictícia. Tem como objetivo centralizar as operações de RH e gerenciamento de projetos.

---

## Funcionalidades Atuais

O projeto está estruturado em módulos (apps do Django). As funcionalidades implementadas até o momento são:

### 1. Módulo de Autenticação (App: `registration`)
Sistema de autenticação de usuários construído com Views Baseadas em Função (FBVs) para total controle do fluxo.
* **Registro de Usuário:** Página pública para criação de novas contas (`UserCreationForm`).
* **Login:** Página de login com validação robusta via `AuthenticationForm`.
* **Logout:** Funcionalidade de encerramento de sessão.
* **Navegação Dinâmica:** O `base.html` exibe links de "Login/Registro" ou "Olá, [usuário] / Sair" com base no status de autenticação (`user.is_authenticated`).

### 2. Módulo de Colaboradores (App: `profiles`)
Sistema completo de Gerenciamento (CRUD) dos perfis de colaboradores, construído com Views Baseadas em Classe (CBVs).
* **Listagem (`ListView`):** Exibe todos os perfis de colaboradores.
* **Detalhes (`DetailView`):** Exibe as informações de um colaborador específico.
* **Criação (`CreateView`):** Permite que um administrador associe um `User` existente a um novo `CollaboratorProfile` (cargo, departamento, etc.).
* **Atualização (`UpdateView`):** Permite a edição de perfis existentes.
* **Deleção (`DeleteView`):** Permite a exclusão de um perfil, com página de confirmação.

### 3. Segurança e Estrutura
* **Proteção de Views:** Todas as views do CRUD de Colaboradores são protegidas com `LoginRequiredMixin`, exigindo que o usuário esteja autenticado para acessá-las.
* **Herança de Templates:** O projeto utiliza um `base.html` global (na pasta raiz `templates/`) para garantir um layout coeso e seguir o princípio DRY (Don't Repeat Yourself).
* **Arquivos Estáticos:** Configurado para servir arquivos estáticos (CSS, JS) a partir de um diretório `static/` na raiz do projeto.

---

## 🛠️ Tecnologias Utilizadas

* **Backend:** Python 3.13
* **Framework:** Django 5.2
* **Templates:** Django Templates (HTML)
* **Banco de Dados:** SQLite (padrão de desenvolvimento)

---

## Como Rodar o Projeto (Ambiente de Desenvolvimento)

Siga os passos abaixo para configurar e executar o projeto em sua máquina local.

1.  **Clonar o Repositório**
    ```bash
    git clone [URL_DO_SEU_REPOSITÓRIO]
    cd connectahub-project
    ```

2.  **Criar e Ativar o Ambiente Virtual (venv)**
    ```bash
    # Windows
    python -m venv venv
    .\venv\Scripts\activate

    # macOS / Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instalar as Dependências**
    ```bash
    pip install Django
    # Adicionar outras dependências aqui (ex: pip install -r requirements.txt)
    ```

4.  **Executar as Migrações**
    O Django precisa criar as tabelas do banco de dados (incluindo as de `User`, `CollaboratorProfile`, etc.).
    ```bash
    python manage.py migrate
    ```

5.  **Criar um Superusuário**
    Para acessar o `/admin` e testar as views protegidas, você precisa de uma conta de administrador.
    ```bash
    python manage.py createsuperuser
    ```

6.  **Rodar o Servidor**
    ```bash
    python manage.py runserver
    ```

    Agora você pode acessar o projeto em `http://127.0.0.1:8000/`.

---

## Roadmap (Próximos Passos)

* **Módulo de Tarefas (App: `tasks`):**
    * *Status: Em Análise de Requisitos.*
    * Implementar um sistema de gerenciamento de tarefas (CRUD) que se relacione com os Colaboradores.

* **Estilização (Frontend):**
    * *Status: Em andamento*

* **Permissões Avançadas:**
    * *Status: Planejado.*
    * Refinar o sistema de permissões (ex: "Apenas usuários do grupo 'RH' podem criar/editar/excluir colaboradores").