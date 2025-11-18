from sqlalchemy import Column, Integer, String, orm


Base = orm.declarative_base()


"""Database Models"""
"""This file contains a parent class for all types of resources managed by LabSpark.
Each resource type (e.g., VM, Storage, Network) will inherit from this base class.
It includes diferent attributes common to all resources, such as id, tenant_id, name, physical location and notes.
ALl the necessary informations to improve resource management and tracking in a multi-tenant environment.
This app is designed to be used in a learning environment for devops, iac and cloud computing concepts.
I decided to write it because I couldn't find any open-source project that met my specific needs for a lab environment not beeing an overhead.
It should be able to locate kubernetes clusters, virtual machines, storage units and network devices across multiple physical hosts.
REtrieve ip addresses, a status for the project (deployed, finished, in progress, not started) and other useful information for lab management.
"""


class Resource(Base):
    __tablename__ = "resources"

    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(String, index=True)
    name = Column(String, index=True)
    physical_location = Column(String, index=True)
    notes = Column(String, index=True)
    resource_type = Column(String, index=True)  # e.g., VM, Storage, Network
    status = Column(String, index=True)  # e.g., deployed, finished, in progress, not started
    ip_address = Column(String, index=True)
    project_id = Column(String, index=True)  # To link resources to specific projects
    owner = Column(String, index=True)  # To track who is responsible for the resource (me for the MVP)
    created_at = Column(String, index=True)
    updated_at = Column(String, index=True)
    def __repr__(self):
        return f"<Resource(id={self.id}, name={self.name}, type={self.resource_type}, status={self.status})>"
